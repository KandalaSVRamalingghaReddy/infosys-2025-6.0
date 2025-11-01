import os
import json
from typing import List
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
from langchain_core.output_parsers import PydanticOutputParser
from models.gemini_models import QuestionModel, QuizResponse

# Load environment variables from .env file
load_dotenv()

class GeminiClient:
    def __init__(self):
        self.api_key = os.getenv("GOOGLE_API_KEY")
        
        if not self.api_key:
            raise ValueError("GOOGLE_API_KEY environment variable is not set")
        
        # Initialize the ChatGoogleGenerativeAI client
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.0-flash-exp",
            google_api_key=self.api_key,
            temperature=0.7,
            max_tokens=2048
        )
        
        # Initialize the Pydantic output parser
        self.parser = PydanticOutputParser(pydantic_object=QuizResponse)
    
    def generate_questions(self, topic: str, number_questions: int) -> List[dict]:
        """
        Generate quiz questions using LangChain and Pydantic formatting
        
        Args:
            topic: The subject/topic for question generation
            number_questions: Number of questions to generate
            
        Returns:
            List of question dictionaries
        """
        
        # Create the prompt with format instructions
        format_instructions = self.parser.get_format_instructions()
        
        prompt = f"""
        Generate {number_questions} multiple choice questions about the topic: {topic}
        
        Requirements:
        - Each question should have exactly 4 options
        - Questions should be relevant and educational about {topic}
        - The answer field must contain the exact text of the correct option
        - Make questions challenging but fair
        - Ensure variety in question types (definitions, applications, comparisons, etc.)
        
        {format_instructions}
        
        Topic: {topic}
        Number of questions: {number_questions}
        """
        
        try:
            # Create the message and invoke the LLM
            message = HumanMessage(content=prompt)
            response = self.llm.invoke([message])
            
            # Parse the response using Pydantic
            parsed_response = self.parser.parse(response.content)
            
            # Convert Pydantic models to dictionaries
            questions_dict = []
            for question in parsed_response.questions:
                questions_dict.append({
                    "question": question.question,
                    "options": question.options,
                    "answer": question.answer
                })
            
            return questions_dict
            
        except Exception as e:
            # Fallback: try to parse JSON manually if Pydantic parsing fails
            try:
                # Extract JSON from response if it's wrapped in markdown
                content = response.content.strip()
                if content.startswith('```json'):
                    content = content[7:]
                if content.endswith('```'):
                    content = content[:-3]
                
                # Try to parse as JSON
                json_data = json.loads(content)
                
                # Validate structure
                if isinstance(json_data, dict) and "questions" in json_data:
                    return json_data["questions"]
                elif isinstance(json_data, list):
                    return json_data
                else:
                    raise ValueError("Invalid JSON structure")
                    
            except Exception as fallback_error:
                raise Exception(f"Error generating questions: {str(e)}. Fallback error: {str(fallback_error)}")
    
    def validate_questions(self, questions: List[dict]) -> bool:
        """
        Validate that generated questions meet the required format
        
        Args:
            questions: List of question dictionaries
            
        Returns:
            True if all questions are valid, False otherwise
        """
        try:
            for question in questions:
                # Validate using Pydantic model
                QuestionModel(**question)
            return True
        except Exception:
            return False