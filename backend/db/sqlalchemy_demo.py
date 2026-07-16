import os 
from sqlalchemy import (
    create_engine,
    Column,
    Integer,
    BigInteger,
    String,
    Text,
    Date,
    Boolean,
    ForeignKey
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import (
    declarative_base,
    sessionmaker,
    relationship
)




#env. variables setup 

DB_HOST = os.environ.get("DB_HOST")
DB_PORT = os.environ.get("DB_PORT")
DB_NAME = os.environ.get("DB_NAME")
DB_USER = os.environ.get("DB_USER")
DB_PASSWORD = os.environ.get("DB_PASSWORD")

required = {
    "DB_HOST": DB_HOST,
    "DB_PORT": DB_PORT,
    "DB_NAME": DB_NAME,
    "DB_USER": DB_USER,
    "DB_PASSWORD": DB_PASSWORD,
}

missing = [
    variable 
    for variable, value in required.items() 
    if not value
]

if missing:
    raise EnvironmentError(
        f"Missing environment variables: {', '.join(missing)}" 
    )


#sqlalchemy engine
DATABASE_URL = f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

engine = create_engine(
    DATABASE_URL, #but psycopg2 conn not created yet , these are just configs in the engine 

    pool_size = 10,
    max_overflow=20,
    pool_pre_ping=True,
    echo=True
)


#session factory 

SessionLocal = sessionmaker( #it will ask the engine to create a conn for it's session to be created
    bind = engine,
    autoflush = False,
    autocommit = False,
) 


#base class 
Base = declarative_base() 


