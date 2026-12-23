import streamlit as st
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

context = st.session_state.messages

st.title("CHATBO")

# Display chat messages from history on app rerun
for message in context:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

def add_msg(role, text):
    context.append({"role": role, "content": text})
        
def call_api(chat_context):
    completion = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=chat_context)
    
    add_msg("assistant", completion.choices[0].message.content)
    st.rerun()

# Accept user input
if prompt := st.chat_input("What is up?"):
    # Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(prompt)
    # Add user message to chat history
    add_msg("user", prompt)
    call_api(context)

