import requests
import json

# API endpoint
url = "http://localhost:8000/api/generate-questions"

# Test payload
payload = {
    "topic": "Python Programming",
    "number_questions": 3
}

# Headers
headers = {
    'Content-Type': 'application/json'
}

def test_generate_questions():
    try:
        print("Testing /api/generate-questions endpoint...")
        print(f"Payload: {json.dumps(payload, indent=2)}")
        print("-" * 50)
        
        response = requests.post(url, headers=headers, json=payload)
        
        print(f"Status Code: {response.status_code}")
        print(f"Response Headers: {dict(response.headers)}")
        print("-" * 50)
        
        if response.status_code == 200:
            result = response.json()
            print("✅ SUCCESS!")
            print(f"Generated {len(result['questions'])} questions:")
            print(json.dumps(result, indent=2))
        else:
            print("❌ ERROR!")
            print(f"Response: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("❌ CONNECTION ERROR!")
        print("Make sure the server is running on http://localhost:8000")
        print("Run: uvicorn main:app --reload --host 0.0.0.0 --port 8000")
    except Exception as e:
        print(f"❌ UNEXPECTED ERROR: {str(e)}")

def test_different_topics():
    """Test with different topics and question counts"""
    test_cases = [
        {"topic": "JavaScript", "number_questions": 2},
        {"topic": "Machine Learning", "number_questions": 1},
        {"topic": "Database Design", "number_questions": 4}
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n{'='*60}")
        print(f"TEST CASE {i}: {test_case['topic']}")
        print(f"{'='*60}")
        
        try:
            response = requests.post(url, headers=headers, json=test_case)
            if response.status_code == 200:
                result = response.json()
                print(f"✅ Generated {len(result['questions'])} questions for {test_case['topic']}")
                for j, q in enumerate(result['questions'], 1):
                    print(f"\nQ{j}: {q['question']}")
                    print(f"Options: {q['options']}")
                    print(f"Answer: {q['answer']}")
            else:
                print(f"❌ Failed: {response.status_code} - {response.text}")
        except Exception as e:
            print(f"❌ Error: {str(e)}")

if __name__ == "__main__":
    print("🚀 Starting API Tests...")
    print("="*60)
    
    # Basic test
    test_generate_questions()
    
    # Multiple topic tests
    test_different_topics()
    
    print("\n" + "="*60)
    print("🏁 Tests completed!")