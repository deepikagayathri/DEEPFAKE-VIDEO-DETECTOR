# DeepFake Detector Backend

FastAPI backend for the DeepFake Detector application.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the server:
```bash
python app.py
```

The API will be available at `http://localhost:8000`

## API Documentation

Once the server is running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Database

The SQLite database is created automatically with the following tables:
- `users`: Stores user accounts
- `sessions`: Stores authentication tokens
- `analysis_history`: Stores video analysis results

## Environment Variables

For production, consider adding:
- `SECRET_KEY`: For JWT token signing
- `DATABASE_URL`: For database connection
- `ALLOWED_ORIGINS`: For CORS configuration

