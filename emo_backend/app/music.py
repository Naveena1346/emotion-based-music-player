from fastapi import APIRouter, Depends
from app.schemas import EmotionRequest, EmotionWithMusicResponse
from app.auth import get_current_user

router = APIRouter()

# SAME mapping used everywhere
MUSIC_BY_EMOTION = {
    "happy": [
        "Happy - Pharrell Williams",
        "Can't Stop the Feeling"
    ],
    "sad": [
        "Someone Like You",
        "Let Her Go"
    ],
    "angry": [
        "Believer",
        "Stronger"
    ],
    "neutral": [
        "Let It Be",
        "Perfect"
    ],
    "calm": [
        "Weightless - Marconi Union",
        "River - Leon Bridges",
        "Sunset Lover - Petit Biscuit"
    ]
}

@router.post("/emotion", response_model=EmotionWithMusicResponse)
def detect_emotion(data: EmotionRequest, current_user=Depends(get_current_user)):
    text = data.text.lower()

    if "happy" in text:
        emotion = "happy"
    elif "sad" in text:
        emotion = "sad"
    elif "angry" in text:
        emotion = "angry"
    elif "calm" in text or "relaxed" in text:
        emotion = "calm"
    else:
        emotion = "neutral"

    songs = MUSIC_BY_EMOTION.get(emotion, [])

    return {
        "emotion": emotion,
        "songs": songs
    }