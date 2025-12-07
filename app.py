
import streamlit as st
from sentiment import analyze_sentiment

st.set_page_config(page_title="LiaPlus Chatbot", layout="centered")
st.title("🤖 LiaPlus AI Chatbot with Sentiment Analysis")

if "conversation" not in st.session_state:
    st.session_state.conversation = []
    st.session_state.sentiments = []

user_input = st.text_input("Enter your message:")

if st.button("Send"):
    if user_input.lower() != "exit" and user_input.strip() != "":
        st.session_state.conversation.append(user_input)
        sentiment = analyze_sentiment(user_input)
        st.session_state.sentiments.append(sentiment)

        st.write("Sentiment:", sentiment)
        st.write("Bot: I understand. Tell me more.")

if st.button("End Chat"):
    pos = st.session_state.sentiments.count("Positive")
    neg = st.session_state.sentiments.count("Negative")

    if pos > neg:
        overall = "Positive"
    elif neg > pos:
        overall = "Negative"
    else:
        overall = "Neutral"

    st.subheader("✅ Final Result")
    st.write("Overall Conversation Sentiment:", overall)
