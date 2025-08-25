import streamlit as st
from agent import agent_executor
from redaction import sanitize_text

st.set_page_config(page_title="HR Assistant", layout="centered")

st.title("HR Assistant Chatbot")

if "messages" not in st.session_state:
    st.session_state["messages"] = []


for msg in st.session_state["messages"]:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])


if user_input := st.chat_input("Ask me about policies or leave balance..."):
    st.chat_message("user").markdown(user_input)
    st.session_state["messages"].append({"role": "user", "content": user_input})

    try:
        # response = agent_executor.invoke({"input": user_input})
        # bot_output = response.get("output", "Sorry, I couldn’t generate a response.")
        response = sanitize_text(user_input)
        bot_output = response.get("output", "Sorry, I couldn’t generate a response.")

    except Exception as e:
        bot_output = f" Error: {str(e)}"

    with st.chat_message("assistant"):
        st.markdown(bot_output)
    st.session_state["messages"].append({"role": "assistant", "content": bot_output})
