import streamlit as st
from ai.resume_optimizer import optimize_resume

st.title("📝 Resume Optimizer")

job = st.text_area("Paste Job Description", height=300)

if st.button("Optimize Resume"):

    resume = open("data/resume.txt", encoding="utf-8").read()

    with st.spinner("Optimizing..."):

        new_resume = optimize_resume(resume, job)

    st.markdown(new_resume)