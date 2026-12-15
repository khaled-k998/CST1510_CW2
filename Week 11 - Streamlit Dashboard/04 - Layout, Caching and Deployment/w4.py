import streamlit as st
import pandas as pd
import time

st.set_page_config(page_title="Device issues")

@st.cache_data
def load_devices():
    time.sleep(1)
    return pd.DataFrame({"Issues": [2, 5, 0, 1]}, index=["Router-A", "Router-B", "Switch-1", "Switch-2"])

df = load_devices()
minimum = st.sidebar.slider("Minimum issues", 0, 5, 0)
shown = df[df["Issues"] >= minimum]

left, right = st.columns(2)
left.metric("Devices", len(shown))
right.metric("Open issues", shown["Issues"].sum())
st.bar_chart(shown["Issues"])

# Two identical buttons caused StreamlitDuplicateElementId. Each now has its own key.
if st.button("Click me", key="first"):
    st.write("First button")
if st.button("Click me", key="second"):
    st.write("Second button")
