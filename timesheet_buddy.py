import streamlit as st
import datetime
import random

reminders = [
    "⏰ Don’t forget your timesheet! One click = big impact 🚀",
    "📅 Timesheet time! Logging today saves tomorrow 💼",
    "💡 Quick tip: Timesheet done = Manager happy 😃",
    "⏳ Just 30 seconds for timesheet, lifelong project health 💰"
]

st.set_page_config(page_title="AI Timesheet Buddy", page_icon="🤖")

st.title("🤖 AI Timesheet Buddy")
st.write("Your friendly Ultimatix assistant to remind you about timesheets.")

user = st.text_input("Enter your name:", "Deepika")
today = datetime.date.today()

filled = st.radio("Have you filled today’s timesheet?", ["No", "Yes"])

if filled == "No":
    st.warning(f"Hey {user}, your timesheet for {today} is still pending!")
    st.info(random.choice(reminders))
    st.markdown("[👉 Go to Ultimatix Timesheet](https://www.ultimatix.net)", unsafe_allow_html=True)
else:
    st.success(f"✅ Great job {user}! You’ve already filled your timesheet for {today}. 🎉")
