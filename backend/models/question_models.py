from pydantic import BaseModel, Field
from typing import List

class GenerateQuestionsRequest(BaseModel):
    topic: str = Field(..., min_length=1, max_length=200, description="The topic for question generation")
    number_questions: int = Field(..., ge=1, le=20, description="Number of questions to generate (1-20)")

class QuestionOption(BaseModel):
    question: str
    options: List[str] = Field(..., min_items=2, max_items=6)
    answer: str

class GenerateQuestionsResponse(BaseModel):
    questions: List[QuestionOption]