import streamlit as st
import sqlite3
import pandas as pd

st.title("📋 Saved Jobs")

conn = sqlite3.connect("data/jobs.db")

df = pd.read_sql_query("""
SELECT company, title, location, source
FROM jobs
ORDER BY created_at DESC
""", conn)

st.metric("Total Saved Jobs", len(df))

st.dataframe(df, use_container_width=True)

conn.close()