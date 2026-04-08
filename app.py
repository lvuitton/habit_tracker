import streamlit as st

st.title("Habit Tracker")

if "habits" not in st.session_state:
    st.session_state.habits = []

with st.form("add_habit", clear_on_submit=True):
    habit = st.text_input("Enter in habits")
    submitted = st.form_submit_button("Enter")
    if submitted and habit.strip():
        st.session_state.habits.append({"name": habit.strip(), "checked": False})

for i, habit in enumerate(st.session_state.habits):
    st.session_state.habits[i]["checked"] = st.checkbox(
        habit["name"], value=habit["checked"], key=f"habit_{i}"
    )
