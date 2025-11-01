import requests
import json
import random
import string

def generate_random_email():
    """Generate a random email for testing"""
    random_string = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"user{random_string}@example.com"

def test_new_user_registration():
    """Test registration with a new user"""
    
    BASE_URL = "http://localhost:8000"
    
    # Generate random test data
    email = generate_random_email()
    username = f"user{random.randint(1000, 9999)}"
    
    user_data = {
        "email": email,
        "username": username,
        "password": "testpassword123"
    }
    
    print("🚀 Testing New User Registration...")
    print("=" * 50)
    print(f"Email: {email}")
    print(f"Username: {username}")
    
    try:
        # Test Registration
        print("\n1. Testing Registration...")
        response = requests.post(f"{BASE_URL}/auth/register", json=user_data)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            print("✅ Registration successful!")
            user_info = response.json()
            
            # Test Login
            print("\n2. Testing Login...")
            login_data = {
                "email": email,
                "password": "testpassword123"
            }
            
            login_response = requests.post(f"{BASE_URL}/auth/login", json=login_data)
            print(f"Login Status Code: {login_response.status_code}")
            
            if login_response.status_code == 200:
                token_data = login_response.json()
                print("✅ Login successful!")
                print(f"Token received: {token_data['access_token'][:50]}...")
                
                # Test protected route
                print("\n3. Testing Protected Route...")
                headers = {"Authorization": f"Bearer {token_data['access_token']}"}
                me_response = requests.get(f"{BASE_URL}/auth/me", headers=headers)
                print(f"Protected Route Status: {me_response.status_code}")
                
                if me_response.status_code == 200:
                    print("✅ Protected route access successful!")
                    print(f"User Info: {me_response.json()}")
                else:
                    print(f"❌ Protected route failed: {me_response.text}")
            else:
                print(f"❌ Login failed: {login_response.text}")
        else:
            print(f"❌ Registration failed: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Connection failed. Server is not running!")
        print("\nTo start the server:")
        print("1. Open terminal in backend directory")
        print("2. Run: venv\\Scripts\\activate")
        print("3. Run: uvicorn main:app --reload --host 0.0.0.0 --port 8000")
        print("4. Open browser: http://localhost:8000/docs")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_new_user_registration()