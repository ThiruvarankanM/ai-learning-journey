import streamlit as st
from langchain_community.chat_models import ChatOllama
from langchain.chains import ConversationalRetrievalChain
from langchain.vectorstores import Chroma
from langchain.embeddings import OllamaEmbeddings
from langchain.document_loaders import PyPDFLoader, DirectoryLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
import datetime
import os

# --- Page Setup ---
st.set_page_config(page_title="Local LLM Chatbot + Creative Tools", layout="wide")

# Sidebar - Settings + Tools
st.sidebar.title("Settings & Tools")

llm_model = st.sidebar.selectbox("Select Model", ["llama3", "mistral", "gemma"])
temperature = st.sidebar.slider("Temperature", 0.0, 1.0, 0.3)

uploaded_file = st.sidebar.file_uploader("Upload a PDF", type="pdf")
use_local_folder = st.sidebar.checkbox("Use local folder for documents")

# Tools dropdown
tool = st.sidebar.selectbox(
    "Select Tool",
    ["Chat", "Summarize Text", "Generate Email", "Simple Calculator"]
)

# Clear chat button
if st.sidebar.button("🗑️ Clear Chat"):
    st.session_state.chat_history = []
    if "qa_chain" in st.session_state:
        del st.session_state.qa_chain
    st.experimental_rerun()

# Export chat button
if st.sidebar.button("💾 Export Chat"):
    if "chat_history" in st.session_state and st.session_state.chat_history:
        export_text = ""
        for i, (q, a) in enumerate(st.session_state.chat_history):
            export_text += f"You: {q}\nBot: {a}\n{'-'*30}\n"
        st.sidebar.download_button("Download Chat History", export_text, file_name="chat_history.txt")

# Initialize LLM and Embeddings
llm = ChatOllama(model=llm_model, temperature=temperature)
embedding = OllamaEmbeddings(model=llm_model)

# Load documents and prepare retriever if applicable
docs = []
if uploaded_file:
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.read())
    loader = PyPDFLoader("temp.pdf")
    docs = loader.load_and_split()
elif use_local_folder:
    loader = DirectoryLoader("./docs", recursive=True)
    docs = loader.load()

if docs:
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    texts = splitter.split_documents(docs)
    vectordb = Chroma.from_documents(texts, embedding=embedding)
    retriever = vectordb.as_retriever()
    qa_chain = ConversationalRetrievalChain.from_llm(llm=llm, retriever=retriever)
    st.session_state.qa_chain = qa_chain
else:
    qa_chain = st.session_state.get("qa_chain", None)

# Initialize chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Main app logic depending on tool
st.title("🧠 Local LLM Assistant + Creative Tools")

if tool == "Chat":
    query = st.chat_input("Ask something...")
    if query and qa_chain:
        result = qa_chain({"question": query, "chat_history": st.session_state.chat_history})
        st.session_state.chat_history.append((query, result["answer"]))

    for i, (q, a) in enumerate(st.session_state.chat_history):
        st.markdown(f"**You:** {q}")
        st.markdown(f"**Bot:** {a}")

elif tool == "Summarize Text":
    text = st.text_area("Paste text to summarize")
    if st.button("Summarize"):
        if text.strip():
            prompt = f"Summarize this text briefly:\n\n{text}"
            summary = llm.predict(prompt)
            st.markdown(f"**Summary:** {summary}")
        else:
            st.warning("Please enter text to summarize.")

elif tool == "Generate Email":
    topic = st.text_input("Enter email topic or purpose")
    if st.button("Generate Email"):
        if topic.strip():
            prompt = f"Write a professional email about: {topic}"
            email = llm.predict(prompt)
            st.markdown(f"**Generated Email:**\n\n{email}")
        else:
            st.warning("Please enter a topic.")

elif tool == "Simple Calculator":
    expr = st.text_input("Enter math expression (e.g., 45 * 2 + 10)")
    if st.button("Calculate"):
        try:
            result = eval(expr, {"__builtins__": {}})
            st.markdown(f"**Result:** {result}")
        except Exception as e:
            st.error(f"Invalid expression: {e}")
