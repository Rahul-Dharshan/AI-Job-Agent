import streamlit as st
import pandas as pd
from services.job_service import search_all_jobs

st.title("🔍 Search Jobs")

if st.button("Search Jobs"):

    with st.spinner("Searching companies..."):

        result = search_all_jobs()

    st.success(f"Collected {result['total']} jobs")
    st.info(f"Matched {result['matched']} jobs")
    st.success(f"Saved {result['saved']} new jobs")

    df = pd.DataFrame(result["jobs"])

    st.dataframe(df, use_container_width=True)