#load .env variables
import os 
from dotenv import load_dotenv

load_dotenv() 

DATABASE_URL = os.getenv("DATABASE_URL")


#create async engine
from sqlalchemy.ext.asyncio import create_async_engine 

engine = create_async_engine(
    DATABASE_URL,
    echo = True,
    future = True
)


#create Async Session 
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import sessionmaker

AsyncSessionLocal = sessionmaker(
    bind = engine,
    class_= AsyncSession,
    expire_on_commit= False
)





async def get_db():
    """
    Provides an AsyncSession for each request.

    FastAPI injects this dependency into endpoints.
    The session is automatically closed when the
    request completes.
    """

    async with AsyncSession() as session : #will close by itself cuz of "with"
        yield session #as function pauses till execution 

