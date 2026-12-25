import streamlit as st

st.title("Daily Expense Tracker")
st.write("Track your daily expenses - Food, Travel, Shopping")

# Input
amount = st.number_input("Enter Amount", min_value=0)
category = st.selectbox("Select Category", ["Food", "Travel", "Shopping", "Other"])
note = st.text_input("Note (Optional)")

if st.button("Add Expense"):
    st.success(f"Added Rs. {amount} in {category} - {note}")

st.subheader("Monthly Report Example")
st.write("Food: Rs. 1500")
st.write("Travel: Rs. 800")
st.write("Shopping: Rs. 1200")
st.write("Total Spent: Rs. 3500")
st.write("Savings: Rs. 1500")