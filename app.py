import streamlit as st
import pandas as pd

from modules.explain_topic import explain_topic
from modules.quiz_generator import generate_quiz
from modules.study_plan import generate_study_plan

from utils.database import (
    create_table,
    save_topic,
    update_progress,
    get_topics,
    get_topic_data
)

create_table()

st.set_page_config(page_title="AI Learning Assistant", layout="wide")

st.title("📚 AI Learning Assistant")


# ---------------- SESSION STATE ----------------

if "page" not in st.session_state:
    st.session_state.page = "learn"

if "topic" not in st.session_state:
    st.session_state.topic = ""

if "explanation" not in st.session_state:
    st.session_state.explanation = ""

if "quiz" not in st.session_state:
    st.session_state.quiz = []

if "q_index" not in st.session_state:
    st.session_state.q_index = 0

if "score" not in st.session_state:
    st.session_state.score = 0

if "answered" not in st.session_state:
    st.session_state.answered = False


# ---------------- SIDEBAR ----------------

st.sidebar.header("📖 Saved Topics")

topics = get_topics()

for t in topics:

    if st.sidebar.button(t):

        data = get_topic_data(t)

        if data:
            explanation, score, total = data

            st.session_state.topic = t
            st.session_state.explanation = explanation
            st.session_state.page = "learn"


# ---------------- SCORE DASHBOARD ----------------

st.sidebar.header("📊 Quiz Scores")

score_data = []

for topic in topics:

    data = get_topic_data(topic)

    if data:

        explanation, score, total = data

        if score is not None:

            score_data.append({
                "Topic": topic,
                "Score": f"{score}/{total}"
            })


if score_data:

    df = pd.DataFrame(score_data)

    st.sidebar.dataframe(df, width="stretch")

else:

    st.sidebar.write("No quiz scores yet")


# ---------------- LEARNING PAGE ----------------

if st.session_state.page == "learn":

    topic = st.text_input("Enter a topic to learn")

    if topic and topic != st.session_state.topic:

        st.session_state.topic = topic
        st.session_state.explanation = explain_topic(topic)

        save_topic(
            st.session_state.topic,
            st.session_state.explanation
        )


    if st.session_state.explanation:

        tab1, tab2 = st.tabs(["📖 Explanation", "🗺 Study Plan"])

        with tab1:
            st.write(st.session_state.explanation)

        with tab2:

            if st.button("Generate Study Plan"):

                plan = generate_study_plan(
                    st.session_state.topic
                )

                st.write(plan)


        if st.button("Start Quiz"):

            st.session_state.quiz = generate_quiz(
                st.session_state.topic
            )

            st.session_state.page = "quiz"

            st.session_state.q_index = 0
            st.session_state.score = 0
            st.session_state.answered = False

            st.rerun()


# ---------------- QUIZ PAGE ----------------

elif st.session_state.page == "quiz":

    quiz = st.session_state.quiz
    index = st.session_state.q_index

    progress = min((index + 1) / len(quiz), 1.0)

    # create columns to center quiz
    left, center, right = st.columns([1, 2, 1])

    with center:

        st.progress(progress)

        if index < len(quiz):

            q = quiz[index]

            st.subheader(f"Question {index+1}")
            st.write(q["question"])

            choice = st.radio(
                "Choose your answer",
                q["options"],
                key=f"q{index}"
            )

            if not st.session_state.answered:

                if st.button("Submit Answer"):

                    selected = choice[0]
                    correct = q["answer"]

                    if selected == correct:

                        st.success("Correct!")
                        st.session_state.score += 1

                    else:

                        st.error(f"Wrong! Correct answer: {correct}")

                    st.session_state.answered = True

            else:

                if st.button("Next Question"):

                    st.session_state.q_index += 1
                    st.session_state.answered = False

                    st.rerun()

        else:

            st.subheader("🎉 Quiz Completed")

            st.metric(
                "Final Score",
                f"{st.session_state.score}/{len(quiz)}"
            )

            update_progress(
                st.session_state.topic,
                st.session_state.score,
                len(quiz)
            )

            if st.button("Back to Learning"):

                st.session_state.page = "learn"
                st.session_state.quiz = []

                st.rerun()