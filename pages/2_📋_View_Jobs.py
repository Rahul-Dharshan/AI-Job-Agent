import streamlit as st
import sqlite3
import pandas as pd

conn = sqlite3.connect("data/jobs.db")

df = pd.read_sql_query("SELECT * FROM jobs", conn)

st.title("📋 Saved Jobs")

st.dataframe(df, use_container_width=True)

conn.close()