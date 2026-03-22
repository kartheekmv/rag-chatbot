import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/ask"

st.set_page_config(page_title="RAG Chatbot", layout="wide")

st.title("🧠 RAG Interview Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

        if msg["role"] == "assistant":
            for i, src in enumerate(msg.get("sources", [])):
                with st.expander(f"📄 Source {i+1}: {src['source']}"):
                    st.markdown(src["content"])

# Input
prompt = st.chat_input("Ask a question...")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            res = requests.post(API_URL, json={"question": prompt}).json()

            answer = res["answer"]
            sources = res["sources"]

            # Fake streaming effect
            placeholder = st.empty()
            full_text = ""

            for chunk in answer.split():
                full_text += chunk + " "
                placeholder.markdown(full_text)
            
            # Show sources
            for i, src in enumerate(sources):
                with st.expander(f"📄 Source {i+1}: {src['source']}"):
                    # st.markdown(src["content"])
                    highlighted = src["content"].replace(prompt, f"**{prompt}**")
                    st.markdown(highlighted)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "sources": sources
    })