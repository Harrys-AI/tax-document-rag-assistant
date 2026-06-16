from fastapi import FastAPI
from pydantic import BaseModel

from app.documents import load_document
from app.rag import ask_question


app = FastAPI(
    title="Tax Document RAG Assistant",
    description="A simple RAG API for tax document question answering",
    version="1.0.0"
)


class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "message": "Tax Document RAG Assistant is running"
    }


@app.post("/ask")
def ask(request: QuestionRequest):
    text = load_document("data/tax_sample.txt")
    result = ask_question(request.question, text)
    return result