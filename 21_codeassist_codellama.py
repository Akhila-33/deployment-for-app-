import streamlit as st
import requests
import json

# Ollama API
OLLAMA_URL = "http://localhost:11434/api/generate"

st.set_page_config(page_title="Ollama Chat App", page_icon="🧠")

st.title("🧠 Local AI Chat App (Streamlit + Ollama)")

# Select model
model = st.selectbox(
    "Choose Model",
    ["codellama", "gemma:2b", "nomic-embed-text"]
)

# Session memory
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# User input
prompt = st.text_area("Enter your prompt:", height=150)

def ask_ollama(prompt, model):
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(
            OLLAMA_URL,
            data=json.dumps(payload),
            headers={"Content-Type": "application/json"}
        )

        if response.status_code == 200:
            return response.json().get("response", "")
        else:
            return f"Error: {response.text}"

    except Exception as e:
        return f"Exception: {str(e)}"


# Button
if st.button("Generate Response 🚀"):

    if prompt.strip() == "":
        st.warning("Please enter a prompt")
    else:
        with st.spinner("Thinking... 🤖"):
            response = ask_ollama(prompt, model)

        # save chat
        st.session_state.chat_history.append(("You", prompt))
        st.session_state.chat_history.append(("AI", response))

        st.success("Done!")

# Show chat history
st.subheader("💬 Chat History")

for role, text in st.session_state.chat_history[::-1]:
    if role == "You":
        st.markdown(f"**🧑 You:** {text}")
    else:
        st.markdown(f"**🤖 AI:** {text}")