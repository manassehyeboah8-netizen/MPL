import streamlit as st
import info
import pandas as pd

st.set_page_config(
    page_title="Manasseh's Quiz",
    page_icon="📝",
    layout="centered",   
    initial_sidebar_state="expanded"
)
def Quiz():
    st.markdown("""
    <style>.stApp {background-color: #F0F3FF;}</style>""", unsafe_allow_html=True)

    
    if "score" not in st.session_state:
        st.session_state.score = 0

    if "completed" not in st.session_state:
        st.session_state.completed = set()

    if "answered" not in st.session_state:
        st.session_state.answered = set()


    st.header("Manasseh's Quiz")

    cat = st.number_input("1.What is 9 + 1?", value=None, placeholder="Enter answer")#NEW

    if cat is not None:     
        if st.button("Check Q1"):
            if cat == 10:
                st.success('Correct😝😝😝')
                st.image('Images/Clocked.gif', width=200)

                if "q1" not in st.session_state.answered:
                    st.session_state.score += 1
                    st.session_state.answered.add("q1")
            else:
                st.error('Wrong answer forehead🤣🤣🤣')
                st.image('Images/babyl.gif', width=200)
            if "q1" not in st.session_state.completed:
                st.session_state.completed.add("q1")

    bee = st.selectbox(
    "2.What is apple juice made with:",
    ["", "Apples", "Bananas", "Oranges"])#NEW

    if bee != "":
        if st.button("Check Q2"):
            if bee == "Apples":
                st.success("Correct!")
                st.audio("chimes.wav", autoplay=True)

                if "q2" not in st.session_state.answered:
                    st.session_state.score += 1
                    st.session_state.answered.add("q2")
            else:
                st.error("Try again!")
                st.audio("error.wav", autoplay=True)
            if "q2" not in st.session_state.completed:
                st.session_state.completed.add("q2")

    choices = st.multiselect(
    "3.How do you make the color green:",
    ["Red", "Blue", "Yellow"])#NEW

    if choices:
        if st.button("Check Q3"):
            if set(choices) == {"Yellow", "Blue"}:
                st.success("Correct!")
                st.audio("chimes.wav", autoplay=True)
                st.image('Images/dog.gif', width=200)

                if "q3" not in st.session_state.answered:
                    st.session_state.score += 1
                    st.session_state.answered.add("q3")
            else:
                st.error("Not quite!")
            if "q3" not in st.session_state.completed:
                st.session_state.completed.add("q3")


    answer = st.slider("4.What is 12 + 5?", 0, 20)#NEW

    if st.button("Check Answer"):
        if answer == 17:
            st.success("Correct!")

            if "q4" not in st.session_state.answered:
                st.session_state.score += 1
                st.session_state.answered.add("q4")
        else:
            st.error("Try again!")
        if "q4" not in st.session_state.completed:
            st.session_state.completed.add("q4")

    cry = st.selectbox(
    "5.How many planets are in our Solar System:",
    ["", "2", "5", "8"])#NEW

    if cry != "":
        if st.button("Check Q5"):
            if cry == "8":
                st.success("Correct!")

                if "q5" not in st.session_state.answered:
                    st.session_state.score += 1
                    st.session_state.answered.add("q5")
            else:
                st.error("Try again!")
            if "q5" not in st.session_state.completed:
                st.session_state.completed.add("q5")




    TOTAL_QUESTIONS = 5

    if len(st.session_state.completed) == TOTAL_QUESTIONS:
        st.divider()
        st.header("🎉 Quiz Results")

        final_score = st.session_state.score
        percentage = (final_score / TOTAL_QUESTIONS) * 100

        st.metric("Final Score", f"{final_score} / {TOTAL_QUESTIONS}")
        st.metric("Percentage", f"{percentage:.0f}%")

        st.progress(final_score / TOTAL_QUESTIONS)

        if final_score == TOTAL_QUESTIONS:
            st.success("Perfect Score! 🔥🔥🔥")
            st.balloons()
            st.image('Images/dance.gif', width=200)
        elif percentage >= 60:
            st.success("Great job! 👍")
        else:
            st.warning("Keep practicing 😊")
     
Quiz()


