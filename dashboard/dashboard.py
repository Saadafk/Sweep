import pandas as pd
import httpx
import streamlit as st

API_URL = "http://localhost:8000"

st.title("Sweep")
st.write("IT helpdesk tickets, sorted automatically")

stats = httpx.get(API_URL + "/stats").json()
col1, col2 = st.columns(2)
col1.metric("Total tickets", stats["total"])
col2.metric("Open tickets", stats["open"])
col3, col4 = st.columns(2)
col3.subheader("By category")
col3.bar_chart(pd.Series(stats["by_category"]))
col4.subheader("By priority")
col4.bar_chart(pd.Series(stats["by_priority"]))

st.subheader("All tickets")
tickets = httpx.get(API_URL + "/tickets").json()
st.dataframe(tickets)