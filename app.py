import streamlit as st
from main_logic import analyze_password

st.title("🔐 LLM-Based Password Strength Analyzer")

password = st.text_input("Enter your password", type="password")

if st.button("Analyze"):
    if password:
        rule_result, llm_result = analyze_password(password)

        st.subheader("📊 Rule-Based Result:")
        st.write(rule_result)

        st.subheader("🤖 LLM-Based Analysis:")
        st.write(llm_result)
    else:
        st.warning("Please enter a password")