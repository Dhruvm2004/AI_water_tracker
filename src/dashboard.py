import streamlit as st
import requests

st.title("💧 AI Water Tracker")

# User input
user_id = st.number_input("Enter User ID", min_value=1, step=1)

# Add water
st.subheader("Add Water Intake")

amount = st.number_input("Enter amount (ml)", min_value=0)

if st.button("Add Water"):
    res = requests.post(
        f"http://127.0.0.1:8000/add-water?user_id={user_id}&amount={amount}"
    )
    st.success("Water added successfully 💧")

# Show daily intake
st.subheader("Daily Intake")

if st.button("Check Intake"):
    res = requests.get(
        f"http://127.0.0.1:8000/daily-intake?user_id={user_id}"
    )
    data = res.json()
    st.write(f"Total: {data['total_ml']} ml")
    st.write(f"Entries: {data['entries']}")

# AI Advice
st.subheader("AI Advice")

if st.button("Get Advice"):
    res = requests.get(
        f"http://127.0.0.1:8000/ai-advice?user_id={user_id}"
    )
    data = res.json()
    st.write(f"💡 {data['advice']}")