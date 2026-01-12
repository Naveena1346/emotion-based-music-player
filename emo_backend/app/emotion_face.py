from fastapi import APIRouter, UploadFile, File
import cv2
import numpy as np

router = APIRouter(
    prefix="/emotion",
    tags=["Face Emotion"]
)

# Load OpenCV face detector
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

@router.post("/face")
async def detect_emotion_face(file: UploadFile = File(...)):
    contents = await file.read()
    np_img = np.frombuffer(contents, np.uint8)
    frame = cv2.imdecode(np_img, cv2.IMREAD_COLOR)

    if frame is None:
        return {"error": "Invalid image"}

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    if len(faces) == 0:
        return {"emotion": "no_face_detected", "songs": []}

    # TEMP logic until ML model
    emotion = "happy"

    songs = {
        "happy": ["Happy - Pharrell Williams", "Can't Stop the Feeling"],
        "sad": ["Fix You", "Someone Like You"],
        "angry": ["Believer", "Lose Yourself"]
    }

    return {
        "emotion": emotion,
        "faces_detected": len(faces),
        "songs": songs[emotion]
    }