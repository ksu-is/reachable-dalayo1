import streamlit as st

st.title("Reachable")

st.write("Welcome to Reachable, your campus lost and found application!")

st.write("Find lost belongings or report items you have found.")

st.header("Report a Lost Item")

with st.form("lost_item_form"):
    item_name = st.text_input("Item name")
    description = st.text_area("Describe your lost item")
    location = st.text_input("Last known location")
    date_lost = st.date_input("Date lost")

    submitted = st.form_submit_button("Submit Report")

    if submitted:
        st.success("Lost item report submitted!")