from fastapi import APIRouter, HTTPException
import random, string
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.core.database import AsyncSessionLocal
from app.models.user import User
from app.core.security import hash_password
from app.services.utils import send_confirmation_email
from app.schemas.register import UserCreate
from app.schemas.confirm import ConfirmEmail

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register")
async def register(user: UserCreate):
    async with AsyncSessionLocal() as session:
        result = await session.execute(select(User).where(User.email == user.email))
        existing_user = result.scalars().first()
        if existing_user:
            raise HTTPException(status_code=400, detail="Email уже зарегистрирован")
        confirmation_code = "".join(random.choices(string.digits, k=6))
        new_user = User(
            email=user.email,
            name=user.name,
            password_hash=hash_password(user.password),
            is_active=False,
            confirmation_code=confirmation_code
        )
        session.add(new_user)
        await session.commit()
        send_confirmation_email(user.email, confirmation_code)
    return {"message": "Регистрация успешна. Проверьте почту для подтверждения."}


@router.post("/confirm")
async def confirm_email(data: ConfirmEmail):
    async with AsyncSessionLocal() as session:
        result = await session.execute(select(User).where(User.email == data.email))
        user = result.scalars().first()
        if not user:
            raise HTTPException(status_code=404, detail="Пользователь не найден")
        if user.is_active:
            return {"message": "Email уже подтверждён"}
        if user.confirmation_code != data.code:
            raise HTTPException(status_code=400, detail="Неверный код")
        user.is_active = True
        user.confirmation_code = None
        session.add(user)
        await session.commit()
    return {"message": "Email подтверждён успешно"}
