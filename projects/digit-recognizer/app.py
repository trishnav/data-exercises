"""Upload a photo of one digit and see what the network reads. Run: streamlit run app.py"""
import pandas as pd
import streamlit as st
from PIL import Image

from digits import load_net, prepare, read_digit

st.title("Which digit did I write?")
st.write("Write one digit with a dark pen on white paper. Take a photo from above and upload it.")


@st.cache_resource
def network():
    return load_net()


file = st.file_uploader("Your photo", type=["png", "jpg", "jpeg"])
if file is not None:
    picture = Image.open(file)
    try:
        square = prepare(picture)
    except ValueError as problem:
        st.error(str(problem))
        st.stop()

    left, right = st.columns(2)
    left.image(picture, caption="Your photo")
    right.image(square, caption="What the network sees", width=200)

    shares = read_digit(network(), square)
    digit = int(shares.argmax())
    if shares[digit] < 0.8:
        st.warning(f"Perhaps a {digit}, but I am not sure. Please check it.")
    else:
        st.success(f"I read a {digit}.")
    st.bar_chart(pd.Series(shares, name="share"))
    st.caption("The network always picks one of ten digits, even when the photo shows a cat.")
