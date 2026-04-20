import streamlit as st
import langchainhelper as lh

st.title("le")

# Sidebar input
title = st.sidebar.text_input("What is the title of your story", max_chars=20)

mood = st.sidebar.selectbox(
    "In what mood are you",
    ("sad", "happy", "dark", "rosy")   # removed emojis (better for AI)
)

# Only run when user enters something
if title and mood:
    result = lh.chain.invoke({
        "topic": title,
        "mood": mood
    })
    
    st.subheader("Generated Story")
    st.write(result)