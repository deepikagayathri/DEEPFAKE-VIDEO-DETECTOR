# Quick Start Guide

## 🚀 Running the Application

### Step 1: Start the Backend

Open a terminal and run:

```bash
cd backend
pip install -r requirements.txt
python app.py
```

The backend will start on `http://localhost:8000`

### Step 2: Start the Frontend

Open a new terminal and run:

```bash
cd frontend
npm install
npm run dev
```

The frontend will start on `http://localhost:3000`

### Step 3: Access the Application

Open your browser and navigate to `http://localhost:3000`

## 📝 First Steps

1. **Sign Up**: Create a new account
2. **Login**: Use your credentials to login
3. **Upload Video**: Upload a video file for analysis
4. **View Results**: See if the video is FAKE or REAL
5. **Check History**: View your analysis history

## 🧪 Testing the Mock Logic

The current implementation uses mock analysis logic:
- Upload a file with "fake" in the filename → Returns FAKE (85% confidence)
- Upload any other file → Returns REAL (92% confidence)

Example:
- `my_fake_video.mp4` → FAKE
- `real_video.mp4` → REAL

## 🔧 Troubleshooting

### Backend Issues
- Make sure port 8000 is available
- Check that all Python dependencies are installed
- Verify Python version is 3.8+

### Frontend Issues
- Make sure port 3000 is available
- Clear node_modules and reinstall: `rm -rf node_modules && npm install`
- Check that the backend is running before starting the frontend

### CORS Issues
- Ensure the backend CORS settings match your frontend URL
- Check browser console for CORS errors

## 📚 API Documentation

Once the backend is running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

