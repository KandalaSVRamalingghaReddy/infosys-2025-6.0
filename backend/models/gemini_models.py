from pydantic import BaseModel, Field
from typing import List

class QuestionModel(BaseModel):
    """Pydantic model for a single question"""
    question: str = Field(..., description="The question text")
    options: List[str] = Field(..., min_items=2, max_items=6, description="List of answer options")
    answer: str = Field(..., description="The correct answer from the options")

class QuizResponse(BaseModel):
    """Pydantic model for the complete quiz response"""
    questions: List[QuestionModel] = Field(..., description="List of generated questions")

class QuizRequest(BaseModel):
    """Pydantic model for quiz generation request"""
    topic: str = Field(..., min_length=1, max_length=200, description="Topic for question generation")
    number_questions: int = Field(..., ge=1, le=20, description="Number of questions to generate")