# FastAPI Backend

This is the backend service for the Infosys 2025 Project, built with FastAPI.

## Setup

1. Create a virtual environment:
```bash
python -m venv venv
```

2. Activate the virtual environment:
- Windows:
```bash
.\venv\Scripts\activate
```
- Unix/MacOS:
```bash
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create `.env` file:
```bash
cp .env.example .env
```
Then edit the `.env` file with your configuration.

## Running the Application

To run the development server:
```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

## API Documentation

Once the server is running, you can access:
- Interactive API documentation (Swagger UI): `http://localhost:8000/docs`
- Alternative API documentation (ReDoc): `http://localhost:8000/redoc`

## Project Structure

```
backend/
├── main.py            # Main application file
├── .env.example       # Example environment variables
├── .gitignore        # Git ignore file
├── README.md         # This file
└── requirements.txt   # Python dependencies
```

## Available Endpoints

- `GET /`: Welcome message
- `GET /api/health`: Health check endpoint