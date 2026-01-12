from pydantic import BaseModel, EmailStr
from typing import List, Optional


# ---------- AUTH SCHEMAS ----------

class UserCreate(BaseModel):
    email: EmailStr
    password: str


class UserOut(BaseModel):
    id: int
    email: EmailStr

    model_config = {
        "from_attributes": True
    }


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


# ---------- EMOTION SCHEMAS ----------

class EmotionRequest(BaseModel):
    text: str


class EmotionResponse(BaseModel):
    emotion: str
    songs: List[str]


# ---------- MUSIC SCHEMAS ----------

class MusicResponse(BaseModel):
    emotion: str
    recommendations: List[str]


class EmotionWithMusicResponse(BaseModel):
    emotion: str
    songs: List[str]