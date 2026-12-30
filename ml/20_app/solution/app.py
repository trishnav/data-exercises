"""The page. Run it from the main folder with: streamlit run ml/20_app/app.py"""
import streamlit as st

import logic


# Q5: keep the trained model, so it is trained only once
@st.cache_resource
def get_model():
    return logic.train_model(logic.load_emis())


# Q6: the title and the four inputs
st.title("Will the next EMI bounce?")
income = st.number_input("Monthly income (₹)", min_value=0, value=25000, step=500, key="income")
emi = st.number_input("EMI (₹)", min_value=0, value=5000, step=100, key="emi")
past_bounces = st.number_input("Past bounces", min_value=0, value=0, key="past_bounces")
bounced_last = st.checkbox("The last payment bounced", key="bounced_last")

# Q7 and Q8: the button, the error and the answer
if st.button("Work out the risk", key="go"):
    problem = logic.find_problem(past_bounces, bounced_last, income, emi)
    if problem:
        st.error(problem)
    else:
        percent = logic.risk_percent(get_model(), logic.make_row(past_bounces, bounced_last, income, emi))
        st.metric("Risk of a bounce", f"{percent}%")
        st.write(logic.advice(percent))
