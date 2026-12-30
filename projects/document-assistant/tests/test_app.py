"""Runs the real app without a browser. The language model is a fake."""
import json
import sys
from pathlib import Path

import pytest
import requests
import streamlit as st
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from assistant import model  # noqa: E402
from assistant.answers import NOT_FOUND  # noqa: E402

GOLD = "What interest rate do we charge on a gold loan?"


@pytest.fixture
def app(monkeypatch):
    st.cache_resource.clear()
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    return lambda: AppTest.from_file(str(ROOT / "app.py"), default_timeout=60).run()


def fake(prompt, key):
    if "gold loan" in prompt:
        return '{"answer": null, "source": null, "quote": null}'
    return json.dumps({"answer": "Yes, within 3 days.", "source": 1, "quote": "For 3 days after the money is paid out"})


def test_without_a_key_it_still_shows_pages(app):
    page = app()
    assert not page.exception and "No model is connected" in page.info[0].value
    page.text_input[0].set_value("When do I use FLD-60?").run()
    assert not page.exception
    assert len(page.expander) == 3 and any("06-late-fees" in box.label for box in page.expander)


def test_answer_with_source_and_honest_refusal(app, monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    monkeypatch.setattr(model, "ask", fake)
    page = app()
    page.text_input[0].set_value("Can she give the money back two days after she got it?").run()
    assert not page.exception
    assert page.success[0].value == "Yes, within 3 days."
    assert "08-closing-a-loan" in page.caption[0].value
    page.text_input[0].set_value(GOLD).run()
    assert not page.success and page.warning[0].value == NOT_FOUND


def test_a_broken_model_is_not_a_broken_app(app, monkeypatch):
    def down(prompt, key):
        raise requests.ConnectionError("down")

    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    monkeypatch.setattr(model, "ask", down)
    page = app()
    page.selectbox[0].set_value(GOLD).run()
    assert not page.exception and page.error and len(page.expander) == 3


def test_limit_for_each_visit(app, monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    calls = []
    monkeypatch.setattr(model, "ask", lambda prompt, key: calls.append(1) or fake(prompt, key))
    page = app()
    page.session_state["asked"] = {f"question {n}": {} for n in range(20)}
    page.text_input[0].set_value("One more?").run()
    assert not page.exception and not calls and "limit" in page.warning[0].value
