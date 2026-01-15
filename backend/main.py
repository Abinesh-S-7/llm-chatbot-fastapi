from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
import requests
import json

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "mistral"   # or llama3

chat_history = []

def stream_llm(prompt: str):
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": True
        },
        stream=True
    )

    full_reply = ""

    for line in response.iter_lines():
        if line:
            data = json.loads(line.decode("utf-8"))
            token = data.get("response", "")
            full_reply += token
            yield token

    chat_history.append({
        "user": prompt.split("User:")[-1].strip(),
        "bot": full_reply
    })

@app.post("/chat")
def chat(req: ChatRequest):
    conversation = ""
    for chat in chat_history:
        conversation += f"User: {chat['user']}\n"
        conversation += f"Bot: {chat['bot']}\n"

    conversation += f"User: {req.message}\nBot:"

    return StreamingResponse(
        stream_llm(conversation),
        media_type="text/plain"
    )
