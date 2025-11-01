from fastapi import HTTPException
from utils.gemini_client import GeminiClient
from models.gemini_models import QuizRequest, QuizResponse, QuestionModel
from typing import Dict

class QuestionController:
    def __init__(self):
        self.gemini_client = GeminiClient()
    
    async def generate_questions(self, topic: str, number_questions: int) -> Dict:
        try:
            # Validate input using Pydantic model
            request_data = QuizRequest(topic=topic, number_questions=number_questions)
            
            # Generate questions using Gemini with LangChain
            questions = self.gemini_client.generate_questions(
                request_data.topic, 
                request_data.number_questions
            )
            
            # Validate response format using Pydantic
            if not self.gemini_client.validate_questions(questions):
                raise HTTPException(status_code=500, detail="Generated questions do not meet format requirements")
            
            # Validate that we got the correct number of questions
            if len(questions) != number_questions:
                raise HTTPException(
                    status_code=500, 
                    detail=f"Expected {number_questions} questions, but got {len(questions)}"
                )
            
            # Create validated response using Pydantic
            validated_questions = []
            for q in questions:
                validated_question = QuestionModel(**q)
                validated_questions.append({
                    "question": validated_question.question,
                    "options": validated_question.options,
                    "answer": validated_question.answer
                })
            
            return {"questions": validated_questions}
            
        except HTTPException:
            raise
        except ValueError as ve:
            raise HTTPException(status_code=400, detail=str(ve))
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")