"""The page. Run it with: streamlit run app.py"""
from pathlib import Path

import joblib
import streamlit as st

from loan_model import find_problems, main_reasons, predict_risk

MODEL = Path(__file__).resolve().parent / "model.joblib"


@st.cache_resource
def get_pack():
    return joblib.load(MODEL)


st.set_page_config(page_title="Card payment risk")
st.title("Will this client miss the next payment?")
st.write("A learning project on 30,000 real card clients in Taiwan, 2005. Amounts are in Taiwan dollars.")
st.warning("Do not use this for real decisions. The data is old, from one bank in one country, "
           "and the model gives a chance, not a fact.")

if not MODEL.exists():
    st.error("There is no model yet. Run `python train.py` first.")
    st.stop()
pack = get_pack()

with st.form("client"):
    left, right = st.columns(2)
    client = {
        "credit_limit": left.number_input("Credit limit", 0, 2_000_000, 150_000, step=10_000, key="credit_limit"),
        "bill": left.number_input("Latest bill", -200_000, 2_000_000, 20_000, step=1_000, key="bill"),
        "paid": left.number_input("Last payment made", 0, 2_000_000, 2_000, step=500, key="paid"),
        "late_now": right.number_input("Months late now", 0, 8, 0, key="late_now"),
        "late_before": right.number_input("Months late one month ago", 0, 8, 0, key="late_before"),
        "months_late": right.number_input("Late months in the last 6", 0, 6, 0, key="months_late"),
        "worst_delay": right.number_input("Longest delay in the last 6 months", 0, 8, 0, key="worst_delay"),
    }
    asked = st.form_submit_button("Work out the risk")

if asked:
    problems = find_problems(client)
    if problems:
        for problem in problems:
            st.error(problem)
        st.stop()

    risk = predict_risk(pack, client)
    st.metric("Risk of missing the next payment", f"{risk:.0%}")
    st.caption("On average, 22% of the clients in the data missed it.")
    if risk >= pack["cutoff"]:
        st.subheader("A person should look at this case")
    else:
        st.subheader("No reason to stop this case")
    st.write(f"We ask for a closer look from {pack['cutoff']:.0%}. That line comes from our assumed costs: "
             "50,000 for a missed payment, 10,000 for stopping a good client.")

    raises, lowers = main_reasons(pack, client)
    if raises:
        st.write("**What raises the risk**")
        st.markdown("\n".join(f"- {text}" for text in raises))
    if lowers:
        st.write("**What lowers the risk**")
        st.markdown("\n".join(f"- {text}" for text in lowers))
    if not raises and not lowers:
        st.write("Nothing stands out. This client looks like a typical client who paid.")
    st.caption("Reasons compare this client with a typical client who paid, one value at a time. "
               "They describe the model. They don't prove what causes a missed payment.")

with st.expander("What this model can't do"):
    st.markdown(
        "- It learned from people who already had a card. It says nothing about people who were refused one.\n"
        "- It knows nothing about income, jobs, illness or bad luck.\n"
        "- Sex, age, marriage and education are not used, but the results still differ a little between groups. "
        "See the README.\n"
        "- It predicts one missed payment, not a loan that is never paid back.")
