"""Simple test client to demonstrate calling the generate-questions API.

Usage:
    1) Start the backend (from backend directory):
         python -m uvicorn main:app --reload

    2) Run this script (from repo root or backend folder):
         python backend/test_client.py

    The script reads GOOGLE_API_KEY from the environment if present.
"""
import os
import json
import requests


API_URL = os.getenv("API_URL", "http://127.0.0.1:8000/api/generate-questions")


def run_example():
    payload = {
        "topic": "Linear Algebra",
        "number_question": 3,
    }

    headers = {"Content-Type": "application/json"}

    # If you want to specify the API key for the LM call locally, set it in the env
    # This script doesn't send the LM API key to the backend; the backend reads
    # GOOGLE_API_KEY from its environment when calling the LM.

    print(f"POST {API_URL} -> payload: {json.dumps(payload)}")
    try:
        resp = requests.post(API_URL, json=payload, headers=headers, timeout=30)
    except Exception as e:
        print(f"Request failed: {e}")
        return

    print(f"Status: {resp.status_code}")
    try:
        print(json.dumps(resp.json(), indent=2))
    except Exception:
        print(resp.text)


if __name__ == "__main__":
    print("Test client for /api/generate-questions")
    print("Make sure the backend is running on http://127.0.0.1:8000")
    run_example()
