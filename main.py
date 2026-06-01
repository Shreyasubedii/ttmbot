import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from models import ChatRequest
from chat_engine import get_response
from crisis import contains_crisis_keywords, SAFETY_MESSAGE
from logger import log_chat
from doc_engine import query_documents

load_dotenv()
app = FastAPI(title="TTM Chatbot API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Replace * with your frontend domain in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Welcome to the TTM Chatbot API"}

@app.post("/chat")
def chat_with_memory(request: ChatRequest):
    try:
        session_id = request.session_id
        user_query = request.query

        # Crisis detection
        if contains_crisis_keywords(user_query):
            log_chat(session_id, user_query, SAFETY_MESSAGE, is_crisis=True)
            return {"response": SAFETY_MESSAGE}

        # Normal LLM response
        response = get_response(session_id, user_query)
        log_chat(session_id, user_query, response, is_crisis=False)
        return {"response": response}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/doc-chat")
def chat_with_documents(request: ChatRequest):
    try:
        response = query_documents(request.query)
        return {"response": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))