from fastapi import APIRouter, Depends
from app.schemas import EmotionRequest, EmotionResponse
from app.auth import get_current_user
from app.music import MUSIC_BY_EMOTION
from app.utils import detect_emotion_from_text

router = APIRouter()

@router.post("/emotion", response_model=EmotionResponse)
def detect_emotion(
    data: EmotionRequest,
    current_user=Depends(get_current_user)
):
    # 1. Detect emotion from text
    emotion = detect_emotion_from_text(data.text)

    # 2. Get songs for that emotion
    songs = MUSIC_BY_EMOTION.get(emotion.lower(), [])

    # 3. Return combined response
    return {
        "emotion": emotion,
        "songs": songs
    }