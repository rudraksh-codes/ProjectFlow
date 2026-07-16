from sqlalchemy import (
    Column,
    Integer,
    BigInteger,
    String,
    Text,
    Date,
    Boolean,
    ForeignKey,
    create_engine   
)

from sqlalchemy.dialects.postgresql import JSONB

from sqlalchemy.orm import (
    sessionmaker,
    declarative_base,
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
    DATABASE_URL,
    echo=True
)


#create session 
SessionLocal = sessionmaker(
    bind = engine,
    autoflush=False,
    autocommit = False
)


Base = declarative_base() 
#orm models

