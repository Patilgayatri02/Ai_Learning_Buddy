import streamlit as st

from services.gemini_service import GeminiService
from prompts.prompt_templates import (
    explain_concept_prompt,
    real_life_example_prompt,
    quiz_prompt,
    ask_anything_prompt,
)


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


# Read Gemini API key securely
api_key = st.secrets["GEMINI_API_KEY"]

# Create Gemini service object
gemini_service = GeminiService(api_key)


topic = st.text_input(
    "What do you want to learn today?",
    placeholder="Example: Java OOP, Binary Search, SQL Joins"
)


difficulty = st.selectbox(
    "Select Difficulty Level",
    [
        "Beginner",
        "Intermediate",
        "Advanced"
    ]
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

        if activity == "Explain Concept":
            prompt = explain_concept_prompt(topic, difficulty)

        elif activity == "Real-Life Example":
            prompt = real_life_example_prompt(topic, difficulty)

        elif activity == "Generate Quiz":
            prompt = quiz_prompt(topic, difficulty)

        else:
            prompt = ask_anything_prompt(topic, difficulty)


        with st.spinner("Your AI Learning Buddy is thinking..."):

            response = gemini_service.generate_response(prompt)


        st.subheader("📚 Learning Response")

        st.write(response)