import re
import os
from groq import Groq
from sklearn.linear_model import LogisticRegression
from sklearn.feature_extraction.text import TfidfVectorizer
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

# 1. Regex Patterns (Fastest)
REGEX_RULES = {
    r"login failure|unauthorized": "Security Alert",
    r"disk full|memory usage|cpu high": "Resource Usage",
    r"undefined escalation|failed ticket": "Workflow Error"
}

# 2. Simple Statistical ML (Simulating BERT/LogReg for this guide)
# In a real scenario, you'd load a pre-trained model here.
vectorizer = TfidfVectorizer()
ml_model = LogisticRegression()
# Mock training data
X_train = vectorizer.fit_transform(["system crash on server 40", "database connection timed out"])
y_train = ["Critical System Failure", "Database Error"]
ml_model.fit(X_train, y_train)

def classify_log(log_message):
    # TIER 1: REGEX
    for pattern, label in REGEX_RULES.items():
        if re.search(pattern, log_message, re.IGNORECASE):
            return f"Regex: {label}"

    # TIER 2: Statistical ML
    test_vec = vectorizer.transform([log_message])
    proba = ml_model.predict_proba(test_vec).max()
    if proba > 0.8: # Confidence threshold
        return f"ML Model: {ml_model.predict(test_vec)[0]}"

    # TIER 3: LLM (Groq - Deepseek/Qwen)
    chat_completion = client.chat.completions.create(
        messages=[
            {"role": "system", "content": "Classify this programming log into a short category."},
            {"role": "user", "content": log_message}
        ],
        model="deepseek-r1-distill-llama-70b", # Or 'qwen-2.5-32b'
    )
    return f"LLM: {chat_completion.choices[0].message.content}"