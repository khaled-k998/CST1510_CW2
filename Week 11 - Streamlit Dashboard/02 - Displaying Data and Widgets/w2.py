import pandas as pd
import streamlit as st

df = pd.DataFrame({
    "name": ["Router-A", "Router-B", "Switch-1", "Switch-2"],
    "type": ["router", "router", "switch", "switch"],
    "open_issues": [2, 5, 0, 1]
})
st.dataframe(df)

flagged = len(df[df["open_issues"] > 0])
st.metric("Flagged devices", flagged)
if flagged > 0:
    st.warning(f"{flagged} devices need attention.")
else:
    st.success("No issues found.")

limit = st.slider("More than", 0, 5, 0)
st.dataframe(df[df["open_issues"] > limit])

name = st.text_input("Search by name")
st.dataframe(df[df["name"].str.contains(name, case=False, regex=False)])

# The list of types updates when the data changes.
device = st.selectbox("Device type", df["type"].unique())
limit = st.slider("Issues above", 0, 5, 0)
matches = df[(df["type"] == device) & (df["open_issues"] > limit)]
st.metric("Matching devices", len(matches))
st.dataframe(matches)
