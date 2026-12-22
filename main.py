import streamlit as st
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
if "context" not in st.session_state:
    st.session_state.context = []

context = st.session_state.context

def submitted(chat_context):
    completion = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=chat_context)

    context.append({"role": "assistant","content": completion.choices[0].message.content})

with st.form("user_input", clear_on_submit=True):
    user_text = st.text_area("Pergunte qualquer coisa:")
    if st.form_submit_button("Enviar"):
        context.append({"role": "user", "content": user_text})
        submitted(context)

st.write(context)
