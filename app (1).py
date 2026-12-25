import streamlit as st
from groq import Groq

st.title("🤖Personal AI Assistant")
client = Groq(api_key=st.secreاts["GROQ_API_KEY"])

if "chat" not in st.session_state:
    st.session_state.chat = []

if st.sidebar.button("New Chat"):
    st.session_state.chat = []
    st.rerun()

for msg in st.session_state.chat:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

if question := st.chat_input("اكتب رسالتك"):
    st.session_state.chat.append({"role": "user", "content": question})

    with st.chat_message("user"):
        st.write(question)

    try:
        result = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {"role": "system", "content": "أنت مساعد شخصي. رد بلغة المستخدم بوضوح، ولا تخترع معلومات."}
            ] + st.session_state.chat[-9:]
        )
        answer = result.choices[0].message.content or ""
        st.session_state.chat.append({"role": "assistant", "content": answer})
        with st.chat_message("assistant"):
            st.write(answer)
    except Exception as e:
        st.error(f"تعذر الرد: {type(e).__name__}")
