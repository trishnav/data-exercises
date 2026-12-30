import pytest
import requests
from helpers import load

ex = load(__file__, "calling")


class FakeResponse:
    """Looks like the answer of requests.post, but comes from this file."""

    def __init__(self, data=None, status=200):
        self.data, self.status_code = data, status

    def json(self):
        return self.data

    def raise_for_status(self):
        if self.status_code >= 400:
            raise requests.HTTPError(f"status {self.status_code}", response=self)


class FakePost:
    """Remembers what you sent and gives back a prepared answer. No network."""

    def __init__(self, response):
        self.response, self.sent = response, None

    def __call__(self, url, **options):
        self.sent = {"url": url, **options}
        return self.response


GEMINI_ANSWER = {
    "status": "completed",
    "steps": [
        {"type": "thought", "signature": "abc"},
        {"type": "model_output", "content": [{"type": "text", "text": "An EMI is "}, {"type": "text", "text": "a monthly payment."}]},
    ],
}


def http_error(code):
    return requests.HTTPError(f"status {code}", response=FakeResponse(status=code))


def test_q1_cost():
    got = ex.cost(1_000_000, 0, 0.5, 2)
    assert got is not None, "cost() returned nothing. Replace `pass` with your code and return the number."
    assert abs(got - 0.5) < 1e-9
    assert abs(ex.cost(2000, 500, 1.0, 4.0) - 0.004) < 1e-9, "Tokens in and tokens out have different prices."
    assert ex.cost(0, 0, 1, 1) == 0


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_read_env():
    got = ex.read_env("# my keys\nGEMINI_API_KEY=abc123\n\nCITY = Jorhat\n")
    assert got is not None, "read_env() returned nothing."
    assert got == {"GEMINI_API_KEY": "abc123", "CITY": "Jorhat"}
    assert ex.read_env('KEY="a=b="') == {"KEY": "a=b="}, "Split only at the first = and remove the quotes around the value."
    assert ex.read_env("") == {}


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_get_key():
    got = ex.get_key({"GEMINI_API_KEY": "abc123"})
    assert got is not None, "get_key() returned nothing."
    assert got == "abc123"
    for empty in ({}, {"GEMINI_API_KEY": ""}):
        with pytest.raises(RuntimeError, match="GEMINI_API_KEY"):
            ex.get_key(empty)
    with pytest.raises(RuntimeError) as caught:
        ex.get_key({"OTHER_KEY": "secret99"})
    assert "secret99" not in str(caught.value), "Never print the value of a key in an error message."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_read_text():
    got = ex.read_text(GEMINI_ANSWER)
    assert got is not None, "read_text() returned nothing."
    assert got == "An EMI is a monthly payment.", "Join every text part of the model_output steps, and skip the other steps."
    for empty in ({"steps": []}, {}, {"steps": [{"type": "thought"}]}):
        with pytest.raises(ValueError):
            ex.read_text(empty)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_ask():
    post = FakePost(FakeResponse(GEMINI_ANSWER))
    got = ex.ask("What is an EMI?", "abc123", post=post)
    assert got is not None, "ask() returned nothing."
    assert got == "An EMI is a monthly payment."
    assert post.sent["url"] == ex.GEMINI_URL, "The key does not belong in the address."
    assert post.sent["headers"]["x-goog-api-key"] == "abc123"
    assert post.sent["json"]["model"] == ex.GEMINI_MODEL and post.sent["json"]["input"] == "What is an EMI?"
    assert post.sent["json"]["store"] is False
    assert post.sent.get("timeout"), "Always give a timeout, or your program can wait forever."
    with pytest.raises(requests.HTTPError):
        ex.ask("Hi", "wrong", post=FakePost(FakeResponse({"error": "bad key"}, status=403)))


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_ask_local():
    post = FakePost(FakeResponse({"response": "A monthly payment.", "done": True}))
    got = ex.ask_local("What is an EMI?", post=post)
    assert got is not None, "ask_local() returned nothing."
    assert got == "A monthly payment."
    assert post.sent["url"] == ex.OLLAMA_URL
    assert post.sent["json"]["model"] == ex.OLLAMA_MODEL and post.sent["json"]["prompt"] == "What is an EMI?"
    assert post.sent["json"]["stream"] is False, "Without stream=False the answer comes in many small pieces."
    assert post.sent.get("timeout"), "Give this call a timeout too."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_worth_retrying():
    got = ex.worth_retrying(http_error(429))
    assert got is not None, "worth_retrying() returned nothing."
    assert got is True
    assert ex.worth_retrying(http_error(503)) is True
    assert ex.worth_retrying(requests.Timeout()) is True
    assert ex.worth_retrying(requests.ConnectionError()) is True
    assert ex.worth_retrying(http_error(403)) is False, "A wrong key is still wrong in two seconds."
    assert ex.worth_retrying(http_error(400)) is False
    assert ex.worth_retrying(ValueError()) is False


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q8_with_retries():
    def script(*events):
        left = list(events)

        def call():
            event = left.pop(0)
            if isinstance(event, Exception):
                raise event
            return event
        return call, left

    waits = []
    call, _ = script(http_error(429), requests.Timeout(), "hello")
    got = ex.with_retries(call, sleep=waits.append)
    assert got is not None, "with_retries() returned nothing."
    assert got == "hello"
    assert waits == [1, 2], "Wait 1 second, then 2, then 4."
    call, left = script(http_error(403), "hello")
    with pytest.raises(requests.HTTPError):
        ex.with_retries(call, sleep=waits.append)
    assert left == ["hello"], "Don't try again after a mistake that waiting can't repair."
    waits.clear()
    call, left = script(*[http_error(503) for _ in range(5)])
    with pytest.raises(requests.HTTPError):
        ex.with_retries(call, tries=3, sleep=waits.append)
    assert len(left) == 2 and waits == [1, 2], "Three tries, and no waiting after the last one."
