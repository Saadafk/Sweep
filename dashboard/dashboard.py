import pandas as pd
import httpx
import streamlit as st

API_URL = "http://localhost:8000"

st.title("Sweep")
st.write("IT helpdesk tickets, sorted automatically")
with st.sidebar.form("new_ticket", clear_on_submit=True):
    st.header("New ticket")
    title = st.text_input("Title")
    description = st.text_area("Description")
    requester = st.text_input("Your name")
    sent = st.form_submit_button("Submit")

if sent:
    response = httpx.post(API_URL + "/tickets", json={
        "title": title,
        "description": description,
        "requester": requester,
    })
    if response.status_code == 200:
        ticket = response.json()
        st.sidebar.success("Ticket #" + str(ticket["id"]) + " sorted as " + ticket["category"] + " / " + ticket["priority"])
    else:
        st.sidebar.error("Please fill in all fields (title needs at least 3 letters)")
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
status = st.selectbox("Show", ["all", "open", "in_progress", "closed"])
if status == "all":
    tickets = httpx.get(API_URL + "/tickets").json()
else:
    tickets = httpx.get(API_URL + "/tickets", params={"status": status}).json()
    st.dataframe(tickets)

st.subheader("Update a ticket")

with st.form("update_ticket"):
    ticket_id = st.number_input("Ticket id", min_value=1, step=1)
    new_status = st.selectbox("New status", ["open", "in_progress", "closed"])
    save = st.form_submit_button("Save")

if save:
    response = httpx.patch(API_URL + f"/tickets/{int(ticket_id)}", json={"status": new_status})
    if response.status_code == 200:
        st.success(f"Ticket #{int(ticket_id)} is now {new_status}")
    else:
        st.error("Could not find that ticket")