# DeepFake Detector Web Application

A full-stack web application for detecting deepfake videos using AI. Built with React + Tailwind CSS frontend and FastAPI backend.

## 🎯 Features

- **User Authentication**: Secure signup, login, and logout functionality
- **Video Analysis**: Upload videos to detect if they're real or fake
- **Analysis History**: View past analysis results
- **Beautiful UI**: Dark theme with purple/black gradients and glassmorphism design
- **Real-time Results**: Dynamic result display with confidence scores and animations

## 📁 Project Structure

```
DeepFakeDetector/
├── backend/
│   ├── app.py              # FastAPI application
│   ├── requirements.txt    # Python dependencies
│   └── deepfake_detector.db # SQLite database (created automatically)
├── frontend/
│   ├── src/
│   │   ├── pages/
│   │   │   ├── Login.jsx
│   │   │   ├── Signup.jsx
│   │   │   └── Dashboard.jsx
│   │   ├── components/
│   │   │   └── Navbar.jsx
│   │   ├── context/
│   │   │   └── AuthContext.jsx
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── index.css
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   └── index.html
└── README.md
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- Node.js 16+
- npm or yarn

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
```

3. Activate the virtual environment:
- Windows:
```bash
venv\Scripts\activate
```
- Linux/Mac:
```bash
source venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Run the backend server:
```bash
python app.py
```

The backend will be running on `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

The frontend will be running on `http://localhost:3000`

## 📡 API Endpoints

### Authentication
- `POST /signup` - Register a new user
- `POST /login` - Login with email and password
- `POST /logout` - Logout current user

### Video Analysis
- `POST /analyze` - Analyze uploaded video (requires authentication)
- `GET /history` - Get analysis history (requires authentication)

## 🎨 Design Features

- **Dark Theme**: Purple and black gradient background
- **Glassmorphism**: Frosted glass effect on cards
- **Smooth Animations**: Fade-in and slide-in transitions
- **Responsive Design**: Works on desktop and mobile devices
- **Modern UI**: Clean and intuitive user interface

## 🔧 Current Implementation

The current version uses **mock analysis logic**:
- If the filename contains "fake", returns FAKE with 85% confidence
- Otherwise, returns REAL with 92% confidence

To integrate a real deepfake detection model, replace the mock logic in `backend/app.py` in the `/analyze` endpoint.

## 🛠️ Technologies Used

### Frontend
- React 18
- React Router DOM
- Tailwind CSS
- Vite
- Axios
- Lucide React (icons)

### Backend
- FastAPI
- SQLite
- Uvicorn
- Python Multipart

## 📝 Notes

- The database file (`deepfake_detector.db`) is created automatically on first run
- User sessions are stored in the database with tokens
- Analysis history is stored per user
- CORS is configured to allow frontend-backend communication

## 🔐 Security Notes

- Passwords are hashed using SHA-256 (for production, consider bcrypt)
- Authentication tokens are stored in localStorage (consider httpOnly cookies for production)
- CORS is configured for development (restrict origins in production)

## 📄 License

This project is open source and available for educational purposes.

