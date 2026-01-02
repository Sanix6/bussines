from pydantic import BaseModel, EmailStr

class ConfirmEmail(BaseModel):
    email: EmailStr
    code: str
