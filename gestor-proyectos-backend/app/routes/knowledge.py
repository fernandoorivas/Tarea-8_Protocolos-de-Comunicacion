from fastapi import APIRouter
from app.schemas.knowledge import QuestionRequest, AnswerResponse
from app.agents.knowledge_agent import answer_question

router = APIRouter()

@router.post("/ask", response_model=AnswerResponse)
def ask_question(body: QuestionRequest):

    return answer_question(body)
