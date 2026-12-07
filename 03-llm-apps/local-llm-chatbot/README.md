# Local LLM Chatbot with LangChain & Streamlit

A local chatbot application using LangChain for LLM interface, Ollama for running models locally, ChromaDB for vector storage, and Streamlit for interactive web UI. Supports multiple local models with customizable system prompts and file upload capabilities.

## Features

- Multiple local LLM support: llama3, mistral, gemma
- Customizable system prompts for assistant behavior
- Chat memory with toggle on/off functionality
- Local embedding-based memory using ChromaDB
- Text file upload for context integration
- Real-time chat interface with Streamlit
- Clear chat functionality to reset conversations

## Tech Stack

| Component | Technology |
|-----------|------------|
| LLM Backend | Ollama |
| Embeddings | OllamaEmbeddings (LangChain) |
| Vector Store | ChromaDB |
| Memory | ConversationBufferMemory + Chroma |
| Frontend | Streamlit |

## Setup

### Prerequisites

1. **Install Ollama**: [https://ollama.com/download](https://ollama.com/download)

2. **Pull required models**:
   ```bash
   ollama pull llama3
   ollama pull mistral
   ollama pull gemma
   ```

### Installation

```bash
# Create virtual environment
python3 -m venv ai_env
source ai_env/bin/activate  # macOS/Linux
# ai_env\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt
pip install chromadb  # if not included in requirements
```

### Run Application

```bash
streamlit run chatbot.py
```

Access at: `http://localhost:8501`

## File Upload Feature

- Upload `.txt` files from sidebar
- Text content embedded and stored in ChromaDB
- Model uses uploaded content as conversation context
- Supports multiple file uploads for comprehensive knowledge base

## Memory Management

- **Memory Toggle**: Enable/disable conversation memory
- **Local Storage**: ChromaDB vector store for persistent embeddings
- **Clear Chat**: Reset conversation, memory, and uploaded documents
- **Context Retention**: Maintains relevant information across chat sessions

## Supported Models

- **llama3** (7B) - General purpose conversational AI
- **mistral** - Efficient multilingual model
- **gemma** - Google's lightweight model

Ensure models are downloaded via `ollama pull` before use.

## System Requirements

- Python 3.10+
- Streamlit 1.30+
- LangChain 0.1.16+
- ChromaDB 0.4+
- Ollama installed and running

## Future Enhancements

- PDF parsing support with PyMuPDF
- Chat history export functionality
- Voice input integration with speech recognition
- Advanced embedding strategies for better context retrieval

## License

MIT License
