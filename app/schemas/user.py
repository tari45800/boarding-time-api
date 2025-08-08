

from pydantic import BaseModel


class SignupRequest(BaseModel):
    name: str
    nickName: str
    id: str
    passwd: str
    email: str  
    phone: str | None = None

class SignupResponse(BaseModel):
    message: str
    user_id: str
    email: str
