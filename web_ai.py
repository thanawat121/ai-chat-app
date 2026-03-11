import streamlit as st
import ollama
from datetime import datetime

st.set_page_config(page_title="My AI", page_icon="🤖", layout="centered")

st.title("🤖 Chat rbru ")

# CSS ตกแต่ง
st.markdown("""
<style>
.user {
    background-color: #DCF8C6;
    padding: 10px;
    border-radius: 10px;
    margin-bottom: 10px;
}
.ai {
    background-color: #F1F0F0;
    padding: 10px;
    border-radius: 10px;
    margin-bottom: 10px;
}
</style>
""", unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = []

user = st.text_input("💬 Ask something")

if user:
    now = datetime.now().strftime("%d/%m/%Y %H:%M")

    system = {
        "role": "system",
        "content": f"Current date and time is {now}"
    }

    st.session_state.messages.append({"role": "user", "content": user})

    response = ollama.chat(
        model="llama3",
        messages=[system] + st.session_state.messages
    )

    ai = response["message"]["content"]

    st.session_state.messages.append({"role": "assistant", "content": ai})

# แสดงแชท
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f'<div class="user">🧑 {msg["content"]}</div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="ai">🤖 {msg["content"]}</div>', unsafe_allow_html=True)