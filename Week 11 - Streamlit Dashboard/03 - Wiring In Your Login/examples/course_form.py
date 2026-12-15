import streamlit as st

with st.form("course"):
    name = st.text_input("Name")
    course = st.text_input("Course")
    submitted = st.form_submit_button("Submit")

if submitted:
    st.success(f"{name} is studying {course}.")
