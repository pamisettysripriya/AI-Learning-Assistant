import streamlit as st


def topic_input():
    st.title("AI Learning Assistant")

    topic = st.text_input("Enter a topic you want to learn")

    return topic