from fastapi import FastAPI
from starlette.middleware.sessions import SessionMiddleware
from sqladmin import Admin
from app.core.database import sync_engine  
from app.admin.user import UserAdmin
from app.models.user import Base
from app.routers import auth

app = FastAPI(title="Diplom API", version="1.0.0")
app.add_middleware(SessionMiddleware, secret_key="super-secret-key")

admin = Admin(app, sync_engine)
admin.add_view(UserAdmin)

Base.metadata.create_all(bind=sync_engine)
app.include_router(auth.router)
