# main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from app.core.config import CORS_ORIGINS
from app.db.base import Base
from app.db.session import engine
from app.routers import signup

load_dotenv()


app = FastAPI(title="Boarding Time API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS, 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)
app.include_router(signup.router)

@app.get("/")
def root():
    return {"message": "보딩 타임 API 입니다"}
