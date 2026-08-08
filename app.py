import streamlit as st
import requests

st.title("🛡️ Hybrid Log Classifier")

# Sidebar with examples
st.sidebar.header("📋 Sample Logs to Test")

st.sidebar.subheader("Tier 1: Regex (Fastest)")
st.sidebar.info("Matches specific keywords instantly.")
st.sidebar.code("Multiple login failures on user 9052 account")
st.sidebar.code("Server memory usage is high (98%)")


log_input = st.text_area("Paste your programming log here:")

if st.button("Classify Log"):
    if log_input:
        response = requests.post("https://log-classifier-457s.onrender.com/classify", json={"message": log_input})
        if response.status_code == 200:
            category = response.json()["category"]
            st.success(f"Result: {category}")
    else:
        st.warning("Please enter a log message.")