from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy import create_engine

DATABASE_URL = "postgresql+asyncpg://main:person02@localhost:5432/diplom"
engine = create_async_engine(DATABASE_URL, echo=True)

AsyncSessionLocal = sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False
)

Base = declarative_base()  

SYNC_DATABASE_URL = "postgresql://main:person02@localhost:5432/diplom"
sync_engine = create_engine(SYNC_DATABASE_URL, echo=True)
