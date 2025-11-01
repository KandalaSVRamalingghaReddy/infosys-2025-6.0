# Registration Troubleshooting Guide

## Step 1: Start the Server

1. Open terminal in the backend directory
2. Activate virtual environment:
   ```cmd
   venv\Scripts\activate
   ```
3. Start the server:
   ```cmd
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

You should see output like:
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [12345] using StatReload
INFO:     Started server process [67890]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

## Step 2: Test Server is Running

Open browser and go to: http://localhost:8000

You should see: `{"message": "Hello World"}`

## Step 3: Check API Documentation

Go to: http://localhost:8000/docs

You should see the FastAPI interactive documentation with auth endpoints.

## Step 4: Test Registration

### Option A: Using the test script
```cmd
python test_simple_register.py
```

### Option B: Using curl
```cmd
curl -X POST "http://localhost:8000/auth/register" \
  -H "Content-Type: application/json" \
  -d "{\"email\":\"test@example.com\",\"username\":\"testuser\",\"password\":\"testpass123\"}"
```

### Option C: Using the interactive docs
1. Go to http://localhost:8000/docs
2. Find the POST /auth/register endpoint
3. Click "Try it out"
4. Fill in the request body:
   ```json
   {
     "email": "test@example.com",
     "username": "testuser",
     "password": "testpass123"
   }
   ```
5. Click "Execute"

## Common Issues and Solutions

### Issue 1: Server won't start
**Error:** `ModuleNotFoundError` or import errors

**Solution:**
```cmd
pip install -r requirements.txt
```

### Issue 2: Database errors
**Error:** Database-related errors

**Solution:**
```cmd
python test_db_connection.py
```

### Issue 3: Port already in use
**Error:** `Address already in use`

**Solution:**
```cmd
# Use a different port
uvicorn main:app --reload --host 0.0.0.0 --port 8001
```

### Issue 4: CORS errors (from frontend)
**Error:** CORS policy errors in browser

**Solution:** The server is configured to allow all origins for development.

### Issue 5: Validation errors
**Error:** 422 Unprocessable Entity

**Solution:** Check that your request body matches the expected format:
```json
{
  "email": "valid@email.com",
  "username": "validusername",
  "password": "validpassword"
}
```

## Debug Steps

1. **Check server logs** - Look at the terminal where uvicorn is running
2. **Test database** - Run `python test_db_connection.py`
3. **Test simple registration** - Run `python test_simple_register.py`
4. **Check API docs** - Visit http://localhost:8000/docs

## Expected Successful Registration Response

```json
{
  "id": 1,
  "email": "test@example.com",
  "username": "testuser",
  "is_active": true,
  "created_at": "2024-01-01T12:00:00.000000"
}
```

## Need Help?

If you're still having issues, please share:
1. The exact error message you're seeing
2. The method you're using to test registration
3. The server logs from the terminal