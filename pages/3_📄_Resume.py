import streamlit as st
from ai.resume_parser import extract_text

st.title("📄 Resume")

uploaded = st.file_uploader(
    "Upload Resume",
    type=["pdf", "docx"]
)

if uploaded:

    text = extract_text(uploaded)

    with open("data/resume.txt", "w", encoding="utf-8") as f:
        f.write(text)

    st.success("Resume saved!")

    st.text_area("Resume", text, height=400)