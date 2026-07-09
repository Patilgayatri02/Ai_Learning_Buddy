import streamlit as st
from pathlib import Path

from services.gemini_service import GeminiService

from prompts.prompt_templates import (
    explain_concept_prompt,
    real_life_example_prompt,
    quiz_prompt,
    ask_anything_prompt,
    evaluate_answer_prompt,
)

from database.database_service import (
    create_tables,
    save_learning_activity,
    get_learning_history,
)


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="LearnMate AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ==================================================
# DATABASE SETUP
# ==================================================

create_tables()


# ==================================================
# LOAD CSS
# ==================================================

def load_css(file_path):
    css_path = Path(file_path)

    if css_path.exists():
        with css_path.open("r", encoding="utf-8") as css_file:
            st.markdown(
                f"<style>{css_file.read()}</style>",
                unsafe_allow_html=True,
            )


load_css("styles/style.css")


# ==================================================
# SESSION STATE
# ==================================================

DEFAULT_SESSION_STATE = {
    "quiz_data": None,
    "quiz_topic": "",
    "quiz_difficulty": "",
    "quiz_submitted": False,
    "quiz_score": None,
    "quiz_user_answers": None,
}

for key, value in DEFAULT_SESSION_STATE.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ==================================================
# HELPER FUNCTIONS
# ==================================================

def reset_quiz_result():
    st.session_state.quiz_submitted = False
    st.session_state.quiz_score = None
    st.session_state.quiz_user_answers = None


def show_page_header(title, subtitle, description):
    st.title(title)
    st.markdown(f"### {subtitle}")
    st.write(description)


def show_ai_response(title, response):
    st.divider()
    st.subheader(title)

    with st.container(border=True):
        st.write(response)


# ==================================================
# SIDEBAR
# ==================================================

st.sidebar.title("🎓 LearnMate AI")

st.sidebar.caption(
    "Personalized Learning, Powered by AI"
)

page = st.sidebar.radio(
    "Navigation",
    [
        "Learning Buddy",
        "Learning History",
    ],
)

st.sidebar.divider()

st.sidebar.caption(
    "Learn concepts, practice AI-generated quizzes, "
    "evaluate your answers, and track your progress."
)


# ==================================================
# LEARNING HISTORY PAGE
# ==================================================

if page == "Learning History":

    show_page_header(
        "📊 Learning History",
        "Track Your Learning Progress",
        (
            "Review your quiz performance, revisit studied topics, "
            "and monitor your progress over time."
        ),
    )

    st.divider()

    history = get_learning_history()

    if not history:

        st.info(
            "No learning history is available yet. "
            "Complete your first quiz to start tracking progress."
        )

    else:

        # ==========================================
        # FILTER VALID QUIZ RECORDS
        # ==========================================

        valid_quizzes = [
            record
            for record in history
            if (
                record[4] is not None
                and record[5] is not None
                and record[5] > 0
            )
        ]

        # ==========================================
        # DASHBOARD CALCULATIONS
        # ==========================================

        total_quizzes = len(valid_quizzes)

        topics_studied = len(
            {
                record[1].strip().lower()
                for record in history
                if record[1]
            }
        )

        if valid_quizzes:

            percentages = [
                (record[4] / record[5]) * 100
                for record in valid_quizzes
            ]

            average_score = (
                sum(percentages)
                / len(percentages)
            )

            best_score = max(percentages)

        else:

            average_score = 0
            best_score = 0

        # ==========================================
        # DASHBOARD METRICS
        # ==========================================

        metric_1, metric_2, metric_3, metric_4 = (
            st.columns(4)
        )

        with metric_1:
            st.metric(
                "Total Quizzes",
                total_quizzes,
            )

        with metric_2:
            st.metric(
                "Average Score",
                f"{average_score:.0f}%",
            )

        with metric_3:
            st.metric(
                "Best Score",
                f"{best_score:.0f}%",
            )

        with metric_4:
            st.metric(
                "Topics Studied",
                topics_studied,
            )

        st.divider()

        # ==========================================
        # RECENT ATTEMPTS
        # ==========================================

        st.header("Recent Quiz Attempts")

        st.caption(
            "Your saved quiz results and performance history."
        )

        for record in history:

            topic_name = record[1]
            difficulty_level = record[2]
            activity_name = record[3]
            score = record[4]
            total_questions = record[5]
            created_at = record[6]

            with st.container(border=True):

                left_column, score_column, date_column = (
                    st.columns(
                        [2.4, 1.2, 1.4]
                    )
                )

                with left_column:

                    st.subheader(topic_name)

                    st.caption(
                        f"{activity_name} • "
                        f"{difficulty_level}"
                    )

                with score_column:

                    if (
                        score is not None
                        and total_questions is not None
                    ):

                        st.metric(
                            "Score",
                            f"{score}/{total_questions}",
                        )

                    elif score is not None:

                        st.metric(
                            "Score",
                            score,
                        )

                    else:

                        st.caption(
                            "No score recorded"
                        )

                with date_column:

                    st.markdown("**Completed**")

                    st.caption(created_at)

    st.stop()


# ==================================================
# GEMINI SETUP
# ==================================================

try:
    api_key = st.secrets["GEMINI_API_KEY"]

except KeyError:
    st.error(
        "GEMINI_API_KEY was not found. "
        "Add it to .streamlit/secrets.toml."
    )
    st.stop()


gemini_service = GeminiService(api_key)


# ==================================================
# WEBSITE HEADER
# ==================================================

show_page_header(
    "🎓 LearnMate AI",
    "Personalized Learning, Powered by AI",
    (
        "Learn concepts, practice with AI-generated quizzes, "
        "receive personalized feedback, and track your progress."
    ),
)


# ==================================================
# INTRODUCTION
# ==================================================

with st.container(border=True):

    st.subheader("✨ Learn. Practice. Improve.")

    st.write(
        "Choose any topic and learn at your preferred "
        "difficulty level. LearnMate AI provides personalized "
        "concept explanations, practical examples, interactive "
        "quizzes, question answering, and answer evaluation."
    )

    st.caption(
        "Powered by Gemini AI • Interactive Quizzes • "
        "Personalized Feedback • SQLite Progress Tracking"
    )


st.divider()


# ==================================================
# LEARNING WORKSPACE
# ==================================================

st.header("Start Your Learning Session")

st.write(
    "Enter a topic, choose your difficulty level, "
    "and select how you want LearnMate AI to help you."
)


# ==================================================
# TOPIC AND DIFFICULTY
# ==================================================

topic_column, difficulty_column = st.columns(
    [1.7, 1]
)

with topic_column:

    topic = st.text_input(
        "Learning Topic",
        placeholder=(
            "Example: Java OOP, SQL Joins, "
            "Binary Search..."
        ),
    )


with difficulty_column:

    difficulty = st.selectbox(
        "Difficulty Level",
        [
            "Beginner",
            "Intermediate",
            "Advanced",
        ],
    )


# ==================================================
# LEARNING ACTIVITY
# ==================================================

activity_descriptions = {
    "Explain Concept":
        "Get a clear and structured explanation "
        "of the selected topic.",

    "Real-Life Example":
        "Understand the selected topic using "
        "a practical real-world example.",

    "Generate Quiz":
        "Generate five interactive questions "
        "and test your knowledge.",

    "Ask Anything":
        "Ask a specific question related "
        "to your selected topic.",

    "Evaluate My Answer":
        "Submit your answer and receive "
        "personalized AI feedback.",
}


activity = st.selectbox(
    "Learning Activity",
    list(activity_descriptions.keys()),
)

st.caption(
    activity_descriptions[activity]
)


# ==================================================
# ADDITIONAL INPUTS
# ==================================================

question = ""
learner_answer = ""


if activity == "Ask Anything":

    question = st.text_area(
        "Your Question",
        placeholder=(
            "Example: What is the difference between "
            "abstraction and encapsulation?"
        ),
    )


elif activity == "Evaluate My Answer":

    question = st.text_area(
        "Question",
        placeholder=(
            "Example: What is encapsulation in Java?"
        ),
    )

    learner_answer = st.text_area(
        "Your Answer",
        placeholder="Write your answer here...",
    )


# ==================================================
# START LEARNING
# ==================================================

if st.button(
    "✨ Start Learning with AI",
    use_container_width=True,
):

    # ==============================================
    # VALIDATION
    # ==============================================

    if not topic.strip():

        st.warning(
            "Please enter a learning topic."
        )

    elif (
        activity == "Ask Anything"
        and not question.strip()
    ):

        st.warning(
            "Please enter your question."
        )

    elif (
        activity == "Evaluate My Answer"
        and (
            not question.strip()
            or not learner_answer.strip()
        )
    ):

        st.warning(
            "Please enter both the question "
            "and your answer."
        )

    else:

        # ==========================================
        # EXPLAIN CONCEPT
        # ==========================================

        if activity == "Explain Concept":

            prompt = explain_concept_prompt(
                topic,
                difficulty,
            )

            with st.spinner(
                "Creating your personalized explanation..."
            ):

                response = (
                    gemini_service.generate_response(
                        prompt
                    )
                )

            show_ai_response(
                "📚 Learning Response",
                response,
            )

        # ==========================================
        # REAL-LIFE EXAMPLE
        # ==========================================

        elif activity == "Real-Life Example":

            prompt = real_life_example_prompt(
                topic,
                difficulty,
            )

            with st.spinner(
                "Finding a helpful real-life example..."
            ):

                response = (
                    gemini_service.generate_response(
                        prompt
                    )
                )

            show_ai_response(
                "🌍 Real-Life Example",
                response,
            )

        # ==========================================
        # GENERATE QUIZ
        # ==========================================

        elif activity == "Generate Quiz":

            prompt = quiz_prompt(
                topic,
                difficulty,
            )

            with st.spinner(
                "Creating your personalized quiz..."
            ):

                quiz_data = (
                    gemini_service.generate_quiz(
                        prompt
                    )
                )

            if "error" in quiz_data:

                st.error(
                    quiz_data["error"]
                )

            else:

                st.session_state.quiz_data = (
                    quiz_data
                )

                st.session_state.quiz_topic = (
                    topic
                )

                st.session_state.quiz_difficulty = (
                    difficulty
                )

                reset_quiz_result()

                st.success(
                    "Your personalized quiz is ready!"
                )

        # ==========================================
        # ASK ANYTHING
        # ==========================================

        elif activity == "Ask Anything":

            prompt = ask_anything_prompt(
                topic,
                difficulty,
                question,
            )

            with st.spinner(
                "LearnMate AI is thinking..."
            ):

                response = (
                    gemini_service.generate_response(
                        prompt
                    )
                )

            show_ai_response(
                "💬 AI Tutor Response",
                response,
            )

        # ==========================================
        # EVALUATE ANSWER
        # ==========================================

        elif activity == "Evaluate My Answer":

            prompt = evaluate_answer_prompt(
                topic,
                question,
                learner_answer,
            )

            with st.spinner(
                "Evaluating your answer..."
            ):

                response = (
                    gemini_service.generate_response(
                        prompt
                    )
                )

            show_ai_response(
                "📝 Personalized Feedback",
                response,
            )


# ==================================================
# INTERACTIVE QUIZ
# ==================================================

if (
    activity == "Generate Quiz"
    and st.session_state.quiz_data is not None
):

    st.divider()

    st.header("🧠 Interactive Quiz")

    st.write(
        "Answer all questions and submit the quiz "
        "to receive your score and detailed feedback."
    )

    st.info(
        f"Topic: {st.session_state.quiz_topic}  |  "
        f"Difficulty: "
        f"{st.session_state.quiz_difficulty}"
    )

    questions = (
        st.session_state.quiz_data["questions"]
    )

    user_answers = []

    # ==============================================
    # QUIZ FORM
    # ==============================================

    with st.form("quiz_form"):

        for index, quiz_question in enumerate(
            questions
        ):

            with st.container(border=True):

                st.subheader(
                    f"Question {index + 1}"
                )

                st.write(
                    quiz_question["question"]
                )

                selected_answer = st.radio(
                    "Choose your answer:",
                    options=range(
                        len(
                            quiz_question["options"]
                        )
                    ),
                    format_func=(
                        lambda option_index,
                        options=quiz_question["options"]:
                        options[option_index]
                    ),
                    key=f"quiz_answer_{index}",
                    index=None,
                )

                user_answers.append(
                    selected_answer
                )

        submit_quiz = (
            st.form_submit_button(
                "Submit Quiz",
                use_container_width=True,
            )
        )

    # ==============================================
    # QUIZ SUBMISSION
    # ==============================================

    if submit_quiz:

        unanswered_questions = [
            index + 1
            for index, answer in enumerate(
                user_answers
            )
            if answer is None
        ]

        if unanswered_questions:

            unanswered_text = ", ".join(
                map(
                    str,
                    unanswered_questions,
                )
            )

            st.warning(
                "Please answer all questions before submitting. "
                f"Unanswered questions: {unanswered_text}"
            )

        else:

            score = 0

            for index, quiz_question in enumerate(
                questions
            ):

                if (
                    user_answers[index]
                    == quiz_question["correct_answer"]
                ):

                    score += 1

            # ======================================
            # SAVE RESULT ONCE
            # ======================================

            if not st.session_state.quiz_submitted:

                save_learning_activity(
                    topic=(
                        st.session_state.quiz_topic
                    ),
                    difficulty=(
                        st.session_state.quiz_difficulty
                    ),
                    activity="Quiz",
                    score=score,
                    total_questions=len(
                        questions
                    ),
                )

            st.session_state.quiz_submitted = True

            st.session_state.quiz_score = score

            st.session_state.quiz_user_answers = (
                user_answers.copy()
            )


# ==================================================
# QUIZ RESULT
# ==================================================

if (
    activity == "Generate Quiz"
    and st.session_state.quiz_data is not None
    and st.session_state.quiz_submitted
    and st.session_state.quiz_score is not None
    and st.session_state.quiz_user_answers is not None
):

    questions = (
        st.session_state.quiz_data["questions"]
    )

    score = (
        st.session_state.quiz_score
    )

    saved_answers = (
        st.session_state.quiz_user_answers
    )

    percentage = (
        score
        / len(questions)
    ) * 100

    st.divider()

    st.header("🎯 Quiz Result")

    result_column, feedback_column = (
        st.columns(
            [1, 2]
        )
    )

    with result_column:

        st.metric(
            "Your Score",
            f"{score}/{len(questions)}",
        )

        st.metric(
            "Percentage",
            f"{percentage:.0f}%",
        )

    with feedback_column:

        if percentage >= 80:

            st.success(
                "Excellent work! You have a strong "
                "understanding of this topic."
            )

        elif percentage >= 60:

            st.info(
                "Good effort! Review the explanations "
                "and continue practicing."
            )

        else:

            st.warning(
                "Keep practicing. Review the explanations "
                "and try the topic again."
            )


    # ==============================================
    # ANSWER REVIEW
    # ==============================================

    st.subheader("📖 Answer Review")

    for index, quiz_question in enumerate(
        questions
    ):

        with st.container(border=True):

            st.subheader(
                f"Question {index + 1}"
            )

            st.write(
                quiz_question["question"]
            )

            user_answer_index = (
                saved_answers[index]
            )

            correct_answer_index = (
                quiz_question["correct_answer"]
            )

            if (
                user_answer_index
                == correct_answer_index
            ):

                st.success(
                    "✓ Correct Answer"
                )

            else:

                st.error(
                    "✗ Incorrect Answer"
                )

            st.markdown(
                "**Your Answer:**"
            )

            st.write(
                quiz_question["options"][
                    user_answer_index
                ]
            )

            st.markdown(
                "**Correct Answer:**"
            )

            st.write(
                quiz_question["options"][
                    correct_answer_index
                ]
            )

            st.markdown(
                "**Explanation:**"
            )

            st.write(
                quiz_question["explanation"]
            )