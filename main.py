from fastapi import FastAPI
from pydantic import BaseModel
from retrieval import create_conversation
from generation import get_answer

app = FastAPI()

class ChatRequest(BaseModel):
    conversation_id: str
    query: str


@app.post("/conversation")
def conversation():
    conversation_id = create_conversation()
    return {"conversation_id": conversation_id}


@app.post("/chat")
def chat(request: ChatRequest):
    answer = get_answer(request.conversation_id, request.query)
    return {"answer": answer}