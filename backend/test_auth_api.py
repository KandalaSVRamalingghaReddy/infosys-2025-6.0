import requests
import json

BASE_URL = "http://localhost:8000"

def test_auth_flow():
    """Test the complete authentication flow"""
    
    # Test data
    user_data = {
        "email": "test@example.com",
        "username": "testuser",
        "password": "testpassword123"
    }
    
    login_data = {
        "email": "test@example.com",
        "password": "testpassword123"
    }
    
    print("🚀 Testing Authentication API Flow")
    print("=" * 50)
    
    # 1. Test Registration
    print("\n1. Testing User Registration...")
    try:
        response = requests.post(f"{BASE_URL}/auth/register", json=user_data)
        print(f"Status Code: {response.status_code}")
        if response.status_code == 200:
            print("✅ Registration successful!")
            print(f"Response: {response.json()}")
        else:
            print(f"❌ Registration failed: {response.text}")
    except requests.exceptions.ConnectionError:
        print("❌ Connection failed. Make sure the server is running on http://localhost:8000")
        return
    
    # 2. Test Login
    print("\n2. Testing User Login...")
    try:
        response = requests.post(f"{BASE_URL}/auth/login", json=login_data)
        print(f"Status Code: {response.status_code}")
        if response.status_code == 200:
            token_data = response.json()
            print("✅ Login successful!")
            print(f"Token: {token_data['access_token'][:50]}...")
            access_token = token_data['access_token']
        else:
            print(f"❌ Login failed: {response.text}")
            return
    except Exception as e:
        print(f"❌ Login error: {e}")
        return
    
    # 3. Test Protected Route (Get Current User)
    print("\n3. Testing Protected Route (/auth/me)...")
    headers = {"Authorization": f"Bearer {access_token}"}
    try:
        response = requests.get(f"{BASE_URL}/auth/me", headers=headers)
        print(f"Status Code: {response.status_code}")
        if response.status_code == 200:
            print("✅ Protected route access successful!")
            print(f"User Info: {response.json()}")
        else:
            print(f"❌ Protected route failed: {response.text}")
    except Exception as e:
        print(f"❌ Protected route error: {e}")
    
    # 4. Test Token Verification
    print("\n4. Testing Token Verification...")
    try:
        response = requests.get(f"{BASE_URL}/auth/verify-token", headers=headers)
        print(f"Status Code: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Token verification: {result}")
        else:
            print(f"❌ Token verification failed: {response.text}")
    except Exception as e:
        print(f"❌ Token verification error: {e}")
    
    # 5. Test Logout
    print("\n5. Testing Logout...")
    try:
        response = requests.post(f"{BASE_URL}/auth/logout", headers=headers)
        print(f"Status Code: {response.status_code}")
        if response.status_code == 200:
            print("✅ Logout successful!")
            print(f"Response: {response.json()}")
        else:
            print(f"❌ Logout failed: {response.text}")
    except Exception as e:
        print(f"❌ Logout error: {e}")
    
    print("\n" + "=" * 50)
    print("🎉 Authentication API testing completed!")

if __name__ == "__main__":
    test_auth_flow()