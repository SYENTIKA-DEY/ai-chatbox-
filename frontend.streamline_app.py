import streamlit as st
import requests

st.title("AI Chatbot")

API_URL = "http://127.0.0.1:8000/chat"

def get_response(message):
    response = requests.post(API_URL, json={"message": message})
    return response.json()["reply"]

user_input = st.text_input("Your message:")

if user_input:
    reply = get_response(user_input)
    st.write("Bot:", reply)