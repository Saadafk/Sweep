import httpx
import streamlit as st

API_URL = "http://localhost:8000"

st.title("Sweep")
st.write("IT helpdesk tickets, sorted automatically")

stats = httpx.get(API_URL + "/stats").json()
col1, col2 = st.columns(2)
col1.metric("Total tickets", stats["total"])
col2.metric("Open tickets", stats["open"])

st.subheader("All tickets")
tickets = httpx.get(API_URL + "/tickets").json()
st.dataframe(tickets)