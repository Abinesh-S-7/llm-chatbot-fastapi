LLM-Based AI Chatbot (Offline)

A locally hosted AI chatbot built using FastAPI and an open-source Large Language Model (LLM) via Ollama.  
The chatbot supports real-time token streaming, conversation memory, and a ChatGPT-style web interface.

🚀 Features
- Local LLM (no API keys)
- FastAPI backend
- Real-time token streaming
- ChatGPT-style UI with chat bubbles
- Conversation memory
- Fully offline

🛠️ Tech Stack
- Python
- FastAPI
- Ollama (Mistral / LLaMA)
- HTML, CSS, JavaScript

▶️ How to Run

1. Start Ollama
    Install ollama from their official websitw
    ollama run mistral(in cmd)

2. Start Backend

cd backend
uvicorn main:app --reload

3. Open Frontend

Open frontend/index.html in browser.

