#!/usr/bin/env python3
"""
Test script for the new LangChain-based GeminiClient
"""

import asyncio
from utils.gemini_client import GeminiClient
from models.gemini_models import QuestionModel, QuizResponse

async def test_gemini_client():
    """Test the GeminiClient with LangChain and Pydantic"""
    
    print("🚀 Testing LangChain-based GeminiClient...")
    print("=" * 60)
    
    try:
        # Initialize client
        client = GeminiClient()
        print("✅ GeminiClient initialized successfully")
        
        # Test parameters
        topic = "Python Programming"
        num_questions = 3
        
        print(f"\n📝 Generating {num_questions} questions about '{topic}'...")
        
        # Generate questions
        questions = client.generate_questions(topic, num_questions)
        
        print(f"✅ Generated {len(questions)} questions")
        print("=" * 60)
        
        # Display questions
        for i, q in enumerate(questions, 1):
            print(f"\n🔹 Question {i}:")
            print(f"   Q: {q['question']}")
            print(f"   Options: {q['options']}")
            print(f"   Answer: {q['answer']}")
            
            # Validate each question using Pydantic
            try:
                validated_q = QuestionModel(**q)
                print(f"   ✅ Question {i} validation: PASSED")
            except Exception as e:
                print(f"   ❌ Question {i} validation: FAILED - {e}")
        
        # Test validation method
        print(f"\n🔍 Overall validation: {'✅ PASSED' if client.validate_questions(questions) else '❌ FAILED'}")
        
        print("\n" + "=" * 60)
        print("🎉 Test completed successfully!")
        
    except Exception as e:
        print(f"❌ Test failed: {str(e)}")
        return False
    
    return True

if __name__ == "__main__":
    asyncio.run(test_gemini_client())