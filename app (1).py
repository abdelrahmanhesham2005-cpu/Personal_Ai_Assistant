import streamlit as st
import requests

st.set_page_config(
    page_title="Personal AI Assistant",
    page_icon="🤖"
)

st.title("🤖 Personal AI Assistant")

if "chat" not in st.session_state:
    st.session_state.chat = []

if st.sidebar.button("محادثة جديدة"):
    st.session_state.chat = []
    st.rerun()

for msg in st.session_state.chat:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

if question := st.chat_input("اكتب رسالتك هنا..."):
    st.session_state.chat.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        with st.spinner("بفكر..."):
            try:
                response = requests.post(
                    "http://127.0.0.1:5000/chat",
                    json={"history": st.session_state.chat},
                    timeout=180
                )
                response.raise_for_status()
                answer = response.json()["answer"]
                st.write(answer)

                st.session_state.chat.append({
                    "role": "assistant",
                    "content": answer
                })
            except requests.RequestException:
                st.error("تعذر الاتصال بالمودل. راجع خلية السيرفر.")
