
from flask import Flask, request, jsonify
import tensorflow as tf
import numpy as np
import cv2
import os

app = Flask(__name__)

# Load your trained deepfake model
MODEL_PATH = "model/deepfake_model.h5"
model = tf.keras.models.load_model(MODEL_PATH)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def preprocess_video(video_path):
    """Extracts frames and preprocesses them for the model."""
    cap = cv2.VideoCapture(video_path)
    frames = []
    frame_count = 0
    while True:
        ret, frame = cap.read()
        if not ret or frame_count > 30:  # Limit to 30 frames
            break
        frame = cv2.resize(frame, (128, 128))  # Adjust to model input size
        frame = frame / 255.0
        frames.append(frame)
        frame_count += 1
    cap.release()
    frames = np.array(frames)
    return np.expand_dims(frames, axis=0)

@app.route("/analyze", methods=["POST"])
def analyze_video():
    """Receives a video, runs it through the AI model, and returns real/fake result."""
    if "video" not in request.files:
        return jsonify({"error": "No video uploaded"}), 400

    video = request.files["video"]
    video_path = os.path.join(UPLOAD_FOLDER, video.filename)
    video.save(video_path)

    # Preprocess and predict
    try:
        input_data = preprocess_video(video_path)
        prediction = model.predict(input_data)
        result = "REAL" if prediction[0][0] > 0.5 else "FAKE"
        return jsonify({"result": result})
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        os.remove(video_path)

if __name__ == "__main__":
    app.run(debug=True)

