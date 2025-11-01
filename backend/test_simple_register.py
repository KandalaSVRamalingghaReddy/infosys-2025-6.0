import requests
import json

def test_simple_register():
    """Simple registration test"""
    
    BASE_URL = "http://localhost:8000"
    
    # Test data
    user_data = {
        "email": "test@example.com",
        "username": "testuser",
        "password": "testpassword123"
    }
    
    print("Testing Registration...")
    print(f"URL: {BASE_URL}/auth/register")
    print(f"Data: {json.dumps(user_data, indent=2)}")
    
    try:
        response = requests.post(f"{BASE_URL}/auth/register", json=user_data)
        print(f"\nStatus Code: {response.status_code}")
        print(f"Response Headers: {dict(response.headers)}")
        print(f"Response Text: {response.text}")
        
        if response.status_code == 200:
            print("✅ Registration successful!")
        else:
            print("❌ Registration failed!")
            
    except requests.exceptions.ConnectionError:
        print("❌ Connection failed. Server is not running on http://localhost:8000")
        print("\nTo start the server, run:")
        print("cd backend")
        print("venv\\Scripts\\activate")
        print("uvicorn main:app --reload --host 0.0.0.0 --port 8000")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_simple_register()