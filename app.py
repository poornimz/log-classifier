import streamlit as st
import requests

st.title("🛡️ Hybrid Log Classifier")
log_input = st.text_area("Paste your programming log here:")

if st.button("Classify Log"):
    if log_input:
        response = requests.post("https://log-classifier-457s.onrender.com/classify", json={"message": log_input})
        if response.status_code == 200:
            category = response.json()["category"]
            st.success(f"Result: {category}")
    else:
        st.warning("Please enter a log message.")