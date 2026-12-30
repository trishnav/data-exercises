"""The handbook assistant. Run it: streamlit run app.py"""
import os

import requests
import streamlit as st

from assistant import model
from assistant.answers import answer_question
from assistant.chunks import load_chunks
from assistant.search import Search

MOST_QUESTIONS = 20  # for each visit, so that one visitor can't use up the free quota
EXAMPLES = [
    "Can she give the money back two days after she got it?",
    "When do I use FLD-60?",
    "What interest rate do we charge on a gold loan?",
]


@st.cache_resource(show_spinner="Reading the handbook...")
def get_search():
    return Search(load_chunks())


def get_key():
    try:
        return st.secrets["GEMINI_API_KEY"]
    except (KeyError, FileNotFoundError):
        return os.environ.get("GEMINI_API_KEY", "")


st.title("What does the rule say?")
st.write("Ask the staff handbook of Luit Finance, an invented lender. Every answer shows its page. Don't type real customer data.")

key = get_key()
if not key:
    st.info("No model is connected, so you see the best pages without a written answer.")

example = st.selectbox("Try an example", EXAMPLES, index=None, placeholder="Choose a question")
question = st.text_input("Or ask your own question", max_chars=300).strip() or example

if question:
    chunks = get_search().find(question)
    st.session_state.setdefault("asked", {})
    asked = st.session_state["asked"]
    if key and question not in asked:
        if len(asked) >= MOST_QUESTIONS:
            st.warning("You have reached the limit for this visit. The pages below still work.")
        else:
            try:
                with st.spinner("Reading the pages..."):
                    asked[question] = answer_question(question, chunks, lambda prompt: model.ask(prompt, key))
            except requests.RequestException:
                st.error("The model doesn't answer at the moment. Here are the best pages. Try again in a minute.")

    if question in asked:
        result = asked[question]
        if result["page"]:
            st.success(result["answer"])
            st.caption(f'Source: {result["page"]}. "{result["quote"]}"')
        else:
            st.warning(result["answer"])

    st.subheader("The pages I read")
    for chunk in chunks:
        with st.expander(f'{chunk["page"]}: {chunk["heading"] or "Introduction"}'):
            st.markdown(chunk["text"].split("\n", 1)[1])
