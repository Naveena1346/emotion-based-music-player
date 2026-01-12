from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.auth import router as auth_router
from app.music import router as music_router
from app.emotion_face import router as emotion_face_router

app = FastAPI()

# ✅ CORS (VERY IMPORTANT for Electron)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Include routers ONLY ONCE
app.include_router(auth_router, prefix="/auth")
app.include_router(music_router)
app.include_router(emotion_face_router)

@app.get("/")
def root():
    return {"status": "API running"}