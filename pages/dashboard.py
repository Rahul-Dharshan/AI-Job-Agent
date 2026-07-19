import streamlit as st
import sqlite3
import pandas as pd

conn = sqlite3.connect("data/jobs.db")

df = pd.read_sql_query("SELECT * FROM jobs", conn)

st.title("📊 Dashboard")

c1, c2, c3 = st.columns(3)

c1.metric("Jobs Saved", len(df))
c2.metric("Companies", df["company"].nunique())
c3.metric("Locations", df["location"].nunique())

st.dataframe(df)

conn.close()