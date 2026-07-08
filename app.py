import streamlit as st

from services.gemini_service import GeminiService
from prompts.prompt_templates import (
    explain_concept_prompt,
    real_life_example_prompt,
    quiz_prompt,
    ask_anything_prompt,
    evaluate_answer_prompt,
)


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AI Learning Buddy",
    page_icon="🎓",
    layout="wide"
)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "quiz_data" not in st.session_state:
    st.session_state.quiz_data = None

if "quiz_topic" not in st.session_state:
    st.session_state.quiz_topic = ""

if "quiz_difficulty" not in st.session_state:
    st.session_state.quiz_difficulty = ""

if "quiz_submitted" not in st.session_state:
    st.session_state.quiz_submitted = False


# --------------------------------------------------
# PAGE HEADER
# --------------------------------------------------

st.title("🎓 AI Learning Buddy")
st.subheader("Your Personalized AI Learning Assistant")

st.write(
    "Learn concepts, explore real-life examples, "
    "practice interactive quizzes, and receive personalized feedback."
)


# --------------------------------------------------
# GEMINI SETUP
# --------------------------------------------------

api_key = st.secrets["GEMINI_API_KEY"]

gemini_service = GeminiService(api_key)


# --------------------------------------------------
# USER INPUTS
# --------------------------------------------------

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
        "Ask Anything",
        "Evaluate My Answer"
    ]
)


# --------------------------------------------------
# ADDITIONAL INPUTS
# --------------------------------------------------

question = ""
learner_answer = ""


if activity == "Ask Anything":

    question = st.text_area(
        "What would you like to ask?",
        placeholder=(
            "Example: What is the difference between "
            "abstraction and encapsulation?"
        )
    )


elif activity == "Evaluate My Answer":

    question = st.text_area(
        "Enter the question you answered",
        placeholder="Example: What is encapsulation in Java?"
    )

    learner_answer = st.text_area(
        "Enter your answer",
        placeholder="Write your answer here..."
    )


# --------------------------------------------------
# START LEARNING BUTTON
# --------------------------------------------------

if st.button("Start Learning"):

    if not topic.strip():

        st.warning("Please enter a topic.")


    elif activity == "Ask Anything" and not question.strip():

        st.warning("Please enter your question.")


    elif activity == "Evaluate My Answer" and (
        not question.strip() or not learner_answer.strip()
    ):

        st.warning("Please enter both the question and your answer.")


    else:

        # ------------------------------------------
        # EXPLAIN CONCEPT
        # ------------------------------------------

        if activity == "Explain Concept":

            prompt = explain_concept_prompt(
                topic,
                difficulty
            )

            with st.spinner(
                "Your AI Learning Buddy is thinking..."
            ):

                response = gemini_service.generate_response(prompt)

            st.subheader("📚 Learning Response")
            st.write(response)


        # ------------------------------------------
        # REAL-LIFE EXAMPLE
        # ------------------------------------------

        elif activity == "Real-Life Example":

            prompt = real_life_example_prompt(
                topic,
                difficulty
            )

            with st.spinner(
                "Your AI Learning Buddy is thinking..."
            ):

                response = gemini_service.generate_response(prompt)

            st.subheader("📚 Learning Response")
            st.write(response)


        # ------------------------------------------
        # GENERATE QUIZ
        # ------------------------------------------

        elif activity == "Generate Quiz":

            prompt = quiz_prompt(
                topic,
                difficulty
            )

            with st.spinner(
                "Generating your personalized quiz..."
            ):

                quiz_data = gemini_service.generate_quiz(prompt)


            if "error" in quiz_data:

                st.error(quiz_data["error"])


            else:

                st.session_state.quiz_data = quiz_data

                st.session_state.quiz_topic = topic

                st.session_state.quiz_difficulty = difficulty

                st.session_state.quiz_submitted = False

                st.success("Quiz generated successfully!")


        # ------------------------------------------
        # ASK ANYTHING
        # ------------------------------------------

        elif activity == "Ask Anything":

            prompt = ask_anything_prompt(
                topic,
                difficulty,
                question
            )

            with st.spinner(
                "Your AI Learning Buddy is thinking..."
            ):

                response = gemini_service.generate_response(prompt)

            st.subheader("📚 Learning Response")
            st.write(response)


        # ------------------------------------------
        # EVALUATE ANSWER
        # ------------------------------------------

        elif activity == "Evaluate My Answer":

            prompt = evaluate_answer_prompt(
                topic,
                question,
                learner_answer
            )

            with st.spinner(
                "Evaluating your answer..."
            ):

                response = gemini_service.generate_response(prompt)

            st.subheader("📝 Answer Feedback")
            st.write(response)


# --------------------------------------------------
# DISPLAY INTERACTIVE QUIZ
# --------------------------------------------------

if (
    activity == "Generate Quiz"
    and st.session_state.quiz_data is not None
):

    st.divider()

    st.header("🧠 Interactive Quiz")

    st.write(
        f"**Topic:** {st.session_state.quiz_topic}"
    )

    st.write(
        f"**Difficulty:** {st.session_state.quiz_difficulty}"
    )


    questions = st.session_state.quiz_data["questions"]

    user_answers = []


    # ----------------------------------------------
    # QUIZ FORM
    # ----------------------------------------------

    with st.form("quiz_form"):

        for index, quiz_question in enumerate(questions):

            st.subheader(
                f"Question {index + 1}"
            )

            st.write(
                quiz_question["question"]
            )


            selected_answer = st.radio(
                "Choose your answer:",
                options=range(4),
                format_func=lambda option_index,
                options=quiz_question["options"]:
                    options[option_index],
                key=f"quiz_answer_{index}",
                index=None
            )


            user_answers.append(selected_answer)


        submit_quiz = st.form_submit_button(
            "Submit Quiz"
        )


    # ----------------------------------------------
    # CALCULATE SCORE
    # ----------------------------------------------

    if submit_quiz:

        unanswered_questions = [
            index + 1
            for index, answer in enumerate(user_answers)
            if answer is None
        ]


        if unanswered_questions:

            st.warning(
                "Please answer all questions before submitting."
            )


        else:

            st.session_state.quiz_submitted = True

            score = 0


            for index, quiz_question in enumerate(questions):

                if (
                    user_answers[index]
                    == quiz_question["correct_answer"]
                ):

                    score += 1


            # --------------------------------------
            # DISPLAY SCORE
            # --------------------------------------

            st.divider()

            st.header("📊 Quiz Result")

            st.metric(
                label="Your Score",
                value=f"{score} / {len(questions)}"
            )


            percentage = (
                score / len(questions)
            ) * 100


            if percentage >= 80:

                st.success(
                    "Excellent work! You have a strong understanding of this topic."
                )


            elif percentage >= 60:

                st.info(
                    "Good effort! Review the explanations below to improve further."
                )


            else:

                st.warning(
                    "Keep practicing. Review the explanations and try the topic again."
                )


            # --------------------------------------
            # DISPLAY QUESTION FEEDBACK
            # --------------------------------------

            st.subheader("📖 Answer Review")


            for index, quiz_question in enumerate(questions):

                st.markdown(
                    f"### Question {index + 1}"
                )

                st.write(
                    quiz_question["question"]
                )


                user_answer_index = user_answers[index]

                correct_answer_index = (
                    quiz_question["correct_answer"]
                )


                if (
                    user_answer_index
                    == correct_answer_index
                ):

                    st.success("Correct!")


                else:

                    st.error("Incorrect")


                st.write(
                    "**Your Answer:**",
                    quiz_question["options"][
                        user_answer_index
                    ]
                )


                st.write(
                    "**Correct Answer:**",
                    quiz_question["options"][
                        correct_answer_index
                    ]
                )


                st.write(
                    "**Explanation:**",
                    quiz_question["explanation"]
                )


                st.divider()