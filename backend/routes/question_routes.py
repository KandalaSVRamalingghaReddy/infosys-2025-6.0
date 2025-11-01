from fastapi import APIRouter, HTTPException
from controllers.question_controller import QuestionController
from models.question_models import GenerateQuestionsRequest, GenerateQuestionsResponse

router = APIRouter(prefix="/api", tags=["questions"])
question_controller = QuestionController()

@router.post("/generate-questions", response_model=GenerateQuestionsResponse)
async def generate_questions(request: GenerateQuestionsRequest):
    """
    Generate multiple choice questions based on a given topic.
    
    - **topic**: The subject/topic for question generation
    - **number_questions**: Number of questions to generate (1-20)
    
    Returns a list of questions with multiple choice options and correct answers.
    """
    return await question_controller.generate_questions(
        topic=request.topic,
        number_questions=request.number_questions
    )