import streamlit as st
from database import initialize_database, save_report

initialize_database()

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
        if not item_name.strip() or not description.strip() or not location.strip():
            st.error("Please complete all required fields.")
        else:
            save_report("Lost", item_name, description, location, date_lost)
            st.success("Lost item report submitted!")

st.header("Report a Found Item")

with st.form("found_item_form"):
    found_name = st.text_input("Found item name")
    found_description = st.text_area("Describe the found item")
    found_location = st.text_input("Where was it found?")
    date_found = st.date_input("Date found")

    found_submitted = st.form_submit_button("Submit Found Item")

    if found_submitted:
        if not found_name.strip() or not found_description.strip() or not found_location.strip():
            st.error("Please complete all required fields.")
        else:
            save_report("Found", found_name, found_description, found_location, date_found)
            st.success("Found item report submitted!")