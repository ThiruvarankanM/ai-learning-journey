# AI Learning Journey

How I learned AI, step by step: from my first LLM chatbot and classic ML in mid-2025 to the production agents I build today. Each folder is a self-contained project with its own README.

## Timeline

| When | Milestone |
| --- | --- |
| Jul 2025 | First LLM apps: local chatbot, RAG over PDFs, LangGraph agents |
| Aug 2025 | Classic ML for my Pattern Recognition course: regression, clustering, classification |
| Sep 2025 | Deep learning: CNNs, transfer learning, self-supervised learning, LLM fine-tuning |
| Sep 2025 | Multi-agent systems with LangGraph and CrewAI |
| 2025 – now | Associate AI Engineer at [Jaseci Labs](https://www.jaseci.org): JacCoder agent, JacHammer app builder, Jac compiler |
| 2026 – now | Production client products with [Nexacode AI](https://nexacodeai.org) |

## 01 · ML basics

| Project | What it does | Stack |
| --- | --- | --- |
| [linear-regression-outliers](01-ml-basics/linear-regression-outliers) | Effect of outliers and robust loss functions on linear regression | NumPy, scikit-learn |
| [regression-classification](01-ml-basics/regression-classification) | Logistic regression with gradient descent and Newton's method | NumPy, scikit-learn |
| [kmeans-customer-segmentation](01-ml-basics/kmeans-customer-segmentation) | Customer groups by income and spending score | scikit-learn |
| [email-spam-detection](01-ml-basics/email-spam-detection) | Spam filter with TF-IDF, Naive Bayes and linear SVM | scikit-learn |
| [bank-churn-ann](01-ml-basics/bank-churn-ann) | Predicts which bank customers will leave | TensorFlow |
| [ckd-prediction](01-ml-basics/ckd-prediction) | Chronic kidney disease screening from lab data | scikit-learn, Streamlit |
| [flight-price-prediction](01-ml-basics/flight-price-prediction) | Flight price estimates from route, airline and dates | Random Forest, Flask |

## 02 · Deep learning

| Project | What it does | Stack |
| --- | --- | --- |
| [mnist-pytorch](02-deep-learning/mnist-pytorch) | Handwritten digit CNN, step by step | PyTorch |
| [fashion-mnist-cnn](02-deep-learning/fashion-mnist-cnn) | Clothing classifier with augmentation and TFLite quantization | TensorFlow, TFLite |
| [face-mask-detection](02-deep-learning/face-mask-detection) | Mask detection with a live web demo | TensorFlow, Streamlit |
| [self-supervised-cards](02-deep-learning/self-supervised-cards) | Rotation-prediction pretraining, then fine-tuning on playing cards | PyTorch |
| [llm-finetuning](02-deep-learning/llm-finetuning) | Fine-tuning open LLMs with LoRA | Unsloth, Hugging Face |

## 03 · LLM apps and agents

| Project | What it does | Stack |
| --- | --- | --- |
| [local-llm-chatbot](03-llm-apps/local-llm-chatbot) | Chatbot that runs fully on my machine | Ollama, LangChain, Streamlit |
| [research-qa-assistant](03-llm-apps/research-qa-assistant) | Ask questions over uploaded papers and arXiv articles | LangChain, Gemini |
| [rag-academic-assistant](03-llm-apps/rag-academic-assistant) | RAG over study PDFs | Chroma, HuggingFace embeddings, Gemini |
| [langgraph-task-agent](03-llm-apps/langgraph-task-agent) | Agent that splits a goal into sub-tasks and runs them | LangGraph, Groq |
| [todo-mcp-server](03-llm-apps/todo-mcp-server) | Task manager exposed to Claude Desktop over MCP | Python MCP |
| [goal-mentor-langgraph](03-llm-apps/goal-mentor-langgraph) | Turns a goal into a 4-week plan and tracks progress | LangGraph, Groq |
| [birthday-notifier-n8n](03-llm-apps/birthday-notifier-n8n) | Telegram birthday reminders with AI-written messages | n8n, Google Sheets |
| [web-summarizer-agent](03-llm-apps/web-summarizer-agent) | Summarizes any public web page | LLM APIs |
| [cv-enhancer-crewai](03-llm-apps/cv-enhancer-crewai) | Multi-agent CV review and ATS optimization | CrewAI, Groq |
| [mindbridge-multi-agent](03-llm-apps/mindbridge-multi-agent) | Mental-health chatbot with seven coordinated, crisis-aware agents | LangGraph |
| [jac-travel-genius](03-llm-apps/jac-travel-genius) | Travel itinerary planner | Jac, byLLM, Streamlit |

## Where this led

These projects were practice. My current work is on my [GitHub profile](https://github.com/ThiruvarankanM).
