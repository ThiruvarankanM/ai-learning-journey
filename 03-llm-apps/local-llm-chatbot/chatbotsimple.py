import streamlit as st
from langchain_community.chat_models import ChatOllama
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationChain
from langchain.prompts import PromptTemplate
from langchain.schema import HumanMessage, AIMessage
import datetime
import json
import time

# --- Page Setup ---
st.set_page_config(
    page_title="Thiru's AI Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("🤖 Thiru's AI Assistant")
st.caption("Local LLM chatbot powered by Streamlit + LangChain")

# --- Sidebar Configuration ---
with st.sidebar:
    st.header("🔧 Settings")

    model_name = st.selectbox(
        "Select Model", ["llama3", "mistral", "gemma"], index=0
    )

    st.markdown("---")

    preset_prompts = {
        "Professional Assistant": "You are Thiru's professional assistant.",
        "Creative Partner": "You are Thiru's creative AI partner.",
        "Technical Expert": "You are Thiru's technical AI expert.",
        "Learning Mentor": "You are Thiru's learning mentor."
    }

    selected_preset = st.selectbox("Assistant Type", list(preset_prompts.keys()))

    system_prompt = st.text_area("Custom Prompt", value=preset_prompts[selected_preset])

    memory_enabled = st.checkbox("🧠 Smart Memory", value=True)
    show_analytics = st.checkbox("📊 Show Analytics", value=True)
    typing_effect = st.checkbox("⌨️ Typing Effect", value=True)
    temperature = st.slider("🌡️ Temperature", 0.0, 1.0, 0.7, 0.1)

    if st.button("🗑️ Clear Chat"):
        st.session_state.chat_history = []
        if "conversation_chain" in st.session_state:
            del st.session_state.conversation_chain
        st.rerun()

# --- Session State Init ---
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# --- Analytics (simple) ---
if show_analytics and st.session_state.chat_history:
    st.subheader("📊 Stats")
    user_count = sum(isinstance(m, HumanMessage) for m in st.session_state.chat_history)
    ai_count = sum(isinstance(m, AIMessage) for m in st.session_state.chat_history)
    st.write(f"👤 User: {user_count} | 🤖 AI: {ai_count}")

# --- Chain Setup ---
if "conversation_chain" not in st.session_state or st.session_state.get("model") != model_name:
    memory = ConversationBufferMemory(return_messages=True) if memory_enabled else ConversationBufferMemory(return_messages=True, memory_key=None)

    model = ChatOllama(model=model_name, temperature=temperature)

    prompt = PromptTemplate(
        input_variables=["history", "input"],
        template=f"""{system_prompt}

Previous conversation:
{{history}}

User: {{input}}
Assistant: """
    )

    st.session_state.conversation_chain = ConversationChain(
        llm=model,
        memory=memory,
        prompt=prompt,
        verbose=False
    )
    st.session_state.model = model_name

# --- Display Chat ---
st.subheader("💬 Chat")

for msg in st.session_state.chat_history:
    with st.chat_message("user" if isinstance(msg, HumanMessage) else "assistant"):
        st.markdown(msg.content)

user_input = st.chat_input("Say something...")

if user_input:
    st.session_state.chat_history.append(HumanMessage(content=user_input))
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            start = time.time()
            try:
                response = st.session_state.conversation_chain.predict(input=user_input)
                if typing_effect:
                    placeholder = st.empty()
                    typed = ""
                    for c in response:
                        typed += c
                        placeholder.markdown(typed + "▋")
                        time.sleep(0.01)
                    placeholder.markdown(typed)
                else:
                    st.markdown(response)
                st.session_state.chat_history.append(AIMessage(content=response))
            except Exception as e:
                st.error(f"Error: {str(e)}")
