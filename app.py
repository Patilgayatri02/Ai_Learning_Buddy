import streamlit as st

st.set_page_config(
    page_title="AI Learning Buddy",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 AI Learning Buddy")

st.subheader("Your Personalized AI Learning Assistant")

st.write(
    "Learn concepts, explore real-life examples, "
    "practice quizzes, and receive personalized feedback."
)

topic = st.text_input(
    "What do you want to learn today?",
    placeholder="Example: Java OOP, Binary Search, SQL Joins"
)

difficulty = st.selectbox(
    "Select Difficulty Level",
    ["Beginner", "Intermediate", "Advanced"]
)

activity = st.selectbox(
    "Choose Learning Activity",
    [
        "Explain Concept",
        "Real-Life Example",
        "Generate Quiz",
        "Ask Anything"
    ]
)

if st.button("Start Learning"):
    if not topic.strip():
        st.warning("Please enter a topic.")
    else:
        st.success(f"Topic selected: {topic}")
        st.write(f"Difficulty: {difficulty}")
        st.write(f"Activity: {activity}")