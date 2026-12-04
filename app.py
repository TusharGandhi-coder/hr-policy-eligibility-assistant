
from fastapi import FastAPI
from pydantic import BaseModel

from rag_pipeline import ask_hr_question

# Create FastAPI application
app = FastAPI(
    title="HR Policy Eligibility Assistant",
    description="AI-powered HR policy question-answering API",
    version="1.0"
)

# Define the structure of incoming questions
class QuestionRequest(BaseModel):
    question: str


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "HR Policy Assistant API is running"
    }


# Question-answering endpoint
@app.post("/ask")
def ask_question(request: QuestionRequest):

    result = ask_hr_question(request.question)

    return {
        "question": request.question,
        "answer": result["answer"],
        "sources": result["sources"]
    }
