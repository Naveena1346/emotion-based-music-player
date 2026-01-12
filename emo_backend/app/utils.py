def detect_emotion_from_text(text: str) -> str:
    text = text.lower()

    if any(word in text for word in ["happy", "joy", "excited"]):
        return "happy"
    elif any(word in text for word in ["sad", "down", "cry"]):
        return "sad"
    elif any(word in text for word in ["angry", "mad", "furious"]):
        return "angry"
    elif any(word in text for word in ["calm", "relaxed", "peace"]):
        return "calm"
    else:
        return "neutral"