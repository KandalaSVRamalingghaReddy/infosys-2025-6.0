// Simple test to check if backend is running
// Run this with: node src/test-connection.js

const API_BASE_URL = 'http://localhost:8000';

async function testConnection() {
  console.log('🔍 Testing Backend Connection...');
  console.log('=' * 50);

  try {
    // Test 1: Health check
    console.log('\n1. Testing health endpoint...');
    const healthResponse = await fetch(`${API_BASE_URL}/health`);
    
    if (healthResponse.ok) {
      const healthData = await healthResponse.json();
      console.log('✅ Health check passed:', healthData);
    } else {
      console.log('❌ Health check failed:', healthResponse.status);
    }

    // Test 2: Root endpoint
    console.log('\n2. Testing root endpoint...');
    const rootResponse = await fetch(`${API_BASE_URL}/`);
    
    if (rootResponse.ok) {
      const rootData = await rootResponse.json();
      console.log('✅ Root endpoint works:', rootData);
    } else {
      console.log('❌ Root endpoint failed:', rootResponse.status);
    }

    // Test 3: Test registration endpoint (just check if it exists)
    console.log('\n3. Testing auth endpoints availability...');
    const registerResponse = await fetch(`${API_BASE_URL}/auth/register`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({}) // Empty body to test endpoint existence
    });
    
    // We expect a 422 (validation error) which means the endpoint exists
    if (registerResponse.status === 422) {
      console.log('✅ Auth endpoints are available');
    } else {
      console.log('❌ Auth endpoints might not be working:', registerResponse.status);
    }

  } catch (error) {
    console.log('❌ Connection failed:', error.message);
    console.log('\n🔧 Make sure the backend server is running:');
    console.log('1. cd backend');
    console.log('2. venv\\Scripts\\activate');
    console.log('3. uvicorn main:app --reload --host 0.0.0.0 --port 8000');
  }
}

// For Node.js environment
if (typeof window === 'undefined') {
  // Use node-fetch for Node.js
  const fetch = require('node-fetch');
  testConnection();
} else {
  // Browser environment
  testConnection();
}