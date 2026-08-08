import streamlit as st
import requests

st.title("🛡️ Hybrid Log Classifier")

# Sidebar with examples
st.sidebar.header("📋 Sample Logs to Test")

st.sidebar.subheader("Tier 1: Regex (Fastest)")
st.sidebar.info("Matches specific keywords instantly.")
st.sidebar.code("Multiple login failures on user 9052 account")
st.sidebar.code("Server memory usage is high (98%)")

st.sidebar.subheader("Tier 2: Statistical ML")
st.sidebar.info("Matches patterns using the trained ML model.")
st.sidebar.code("system crash on server 40")
st.sidebar.code("database connection timed out")

st.sidebar.subheader("Tier 3: LLM (Intelligent)")
st.sidebar.info("Used for complex or rare logs.")
st.sidebar.code("The user interface is flickering and the authentication token seems to expire too fast during the checkout process.")
log_input = st.text_area("Paste your programming log here:")

if st.button("Classify Log"):
    if log_input:
        response = requests.post("https://log-classifier-457s.onrender.com/classify", json={"message": log_input})
        if response.status_code == 200:
            category = response.json()["category"]
            st.success(f"Result: {category}")
    else:
        st.warning("Please enter a log message.")