from fastapi import APIRouter
from pydantic import BaseModel

from app.schemas.user import SignupRequest  

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/signup")
async def signup(payload: SignupRequest):
    return {
        "message": "회원가입 요청 받음",
        "data": payload.model_dump(), 
    }
