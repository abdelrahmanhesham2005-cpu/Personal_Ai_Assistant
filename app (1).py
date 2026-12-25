import streamlit as st
from groq import Groq

st.set_page_config(page_title="Personal AI", page_icon="🤖")
st.title("🤖 Personal AI Assistant")

client = Groq(api_key=st.secrets["GROQ_API_KEY"])

system = {
    "role": "system",
    "content": (
        "أنت مساعد شخصي. رد بلغة المستخدم، وبأسلوب واضح وعملي. "
        "حافظ على المصطلحات التقنية، وقل لو مش متأكد."
    )
}

if "chat" not in st.session_state:
    st.session_state.chat = []

if st.sidebar.button("محادثة جديدة"):
    st.session_state.chat = []
    st.rerun()

for msg in st.session_state.chat:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

if question := st.chat_input("اكتب رسالتك هنا..."):
    user_msg = {"role": "user", "content": question}
    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        try:
            with st.spinner("بفكر..."):
                result = client.chat.completions.create(
                    model="openai/gpt-oss-20b",
                    messages=[system] + st.session_state.chat[-10:] + [user_msg]
                )
            answer = result.choices[0].message.content or ""
            st.write(answer)
            st.session_state.chat.extend([
                user_msg,
                {"role": "assistant", "content": answer}
            ])
        except Exception as e:
            st.error(f"تعذر الحصول على الرد: {type(e).__name__}")
