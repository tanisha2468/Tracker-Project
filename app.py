import streamlit as st
import json
from datetime import datetime

# Load saved problems
try:
    with open('problems.json', 'r') as f:
        problems = json.load(f)
except FileNotFoundError:
    problems = []

# Title
st.title("🚀 My LeetCode Tracker")

# Add Problem Section
st.subheader("➕ Add New Problem")

problem_no = st.text_input("Problem Number")
difficulty = st.selectbox("Difficulty", ["Easy", "Medium", "Hard"])
topic = st.text_input("Topic (Array/DP/String/etc)")

if st.button("Add Problem"):
    if problem_no:
        problems.append({
            'number': problem_no,
            'difficulty': difficulty,
            'topic': topic,
            'date': str(datetime.now().date())
        })
        
        with open('problems.json', 'w') as f:
            json.dump(problems, f)
        
        st.success(f"✅ Added problem {problem_no}!")
        st.rerun()  # Refresh to show new problem
    else:
        st.error("❌ Please enter a problem number")

# Stats Section
st.subheader("📊 Your Stats")

if problems:
    total = len(problems)
    easy = len([p for p in problems if p['difficulty'] == 'Easy'])
    medium = len([p for p in problems if p['difficulty'] == 'Medium'])
    hard = len([p for p in problems if p['difficulty'] == 'Hard'])
    
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total", total)
    col2.metric("Easy", easy)
    col3.metric("Medium", medium)
    col4.metric("Hard", hard)
    
    # Show all problems
    st.subheader("📝 All Problems")
    for p in reversed(problems):  # Show newest first
        st.write(f"**Problem #{p['number']}** - {p['difficulty']} - {p['topic']} - {p['date']}")
else:
    st.info("No problems yet! Add one above 👆")