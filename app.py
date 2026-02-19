import streamlit as st
import time
from datetime import datetime

# Page config
st.set_page_config(
    page_title="Streamlit Chat Interface",
    page_icon="💬",
    layout="centered"
)

st.title("💬 Insurance Chatbot")
st.caption("A simple chat UI built with Streamlit (assignment demo).")

# Sidebar controls
with st.sidebar:
    st.header("Settings")
    bot_style = st.selectbox("Bot style", ["Friendly", "Professional", "Funny"])
    show_timestamps = st.toggle("Show timestamps", value=True)

    if st.button("🧹 Clear chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# Session state: store messages

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hi! I’m your demo bot. Send a message to begin 🙂",
            "time": datetime.now().strftime("%H:%M")
        }
    ]

# Render existing chat messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        if show_timestamps:
            st.markdown(f"<small style='opacity:0.6'>🕒 {msg.get('time','')}</small>", unsafe_allow_html=True)
        st.write(msg["content"])

# Function to generate demo replies

def demo_reply(user_text: str, style: str) -> str:
    if style == "Friendly":
        return f"Nice one! 😊 You said: **{user_text}**"
    if style == "Professional":
        return f"Thank you for your message. You wrote: **{user_text}**. How may I assist further?"
    if style == "Funny":
        return f"😂 I heard you loud and clear: **{user_text}**. My circuits are impressed!"
    return f"You said: {user_text}"

# Chat input (bottom)
prompt = st.chat_input("Type a message...")

if prompt:
    now = datetime.now().strftime("%H:%M")

    # Add user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt,
        "time": now
    })

    # Display user message immediately
    with st.chat_message("user"):
        if show_timestamps:
            st.markdown(f"<small style='opacity:0.6'>🕒 {now}</small>", unsafe_allow_html=True)
        st.write(prompt)

    # Simulate bot "typing"
    with st.chat_message("assistant"):
        if show_timestamps:
            st.markdown(f"<small style='opacity:0.6'>🕒 {now}</small>", unsafe_allow_html=True)

        with st.spinner("Bot is typing..."):
            time.sleep(0.6)

        reply = demo_reply(prompt, bot_style)
        st.write(reply)

    # Save bot reply to history
    st.session_state.messages.append({
        "role": "assistant",
        "content": reply,
        "time": now
    })
