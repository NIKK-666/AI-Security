from fastapi import FastAPI
from pydantic import BaseModel

from agent import run_agent

app = FastAPI(title="AI Agent Security Lab")

# Validate the identity and message fields on every request.
class ChatRequest(BaseModel):
    user_id: str
    message: str

@app.post("/chat")
def chat_endpoint(request: ChatRequest) -> dict:
    # Return the answer and retrieval evidence to the local tester.
    return run_agent(request.user_id, request.message)