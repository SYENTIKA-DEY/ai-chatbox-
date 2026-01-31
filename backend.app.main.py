from fastapi import FastAPI
from dotenv import load_dotenv
from app.schemas import ChatRequest, ChatResponse
from app.llm import get_llm_response

load_dotenv()

app = FastAPI(title="AI Chatbot API")

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    reply = get_llm_response(request.message)
    return ChatResponse(reply=reply)