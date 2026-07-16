#psycopg - connection 
#asyncpg - async connection 
#sqlalchemy - engine(configs defined like how to serve), session(A unit of work that manages ORM objects and uses connections from the engine when needed.), orm(class/obj model of python into tables/queries)
#alembic - A schema migration/versioning tool for SQLAlchemy.

# projects = [] List[dict]

import psycopg2
from psycopg2.extras import RealDictCursor
from psycopg2 import DatabaseError
import os

DATABASE_NAME = os.environ.get("DATABASE_NAME")
DATABASE_PASSWORD = os.environ.get("DATABASE_PASSWORD")
DATABASE_USER = os.environ.get("DATABASE_USER")
DATABASE_HOST = os.environ.get("DATABASE_HOST")
DATABASE_PORT = os.environ.get("DATABASE_PORT")

#validate configuration 
required_variables = {
    "DATABASE_HOST": DATABASE_HOST,
    "DATABASE_PORT": DATABASE_PORT,
    "DATABASE_NAME": DATABASE_NAME,
    "DATABASE_USER": DATABASE_USER,
    "DATABASE_PASSWORD": DATABASE_PASSWORD,
}

missing = [
    key
    for key, value in required_variables.items()
    if value is None
]



if missing : 
    raise EnvironmentError(
        f"Missing environment variables: {', '.join(missing)}"
    )


def get_connection():
        return psycopg2.connect(
        host=DATABASE_HOST,
        port=DATABASE_PORT,
        password=DATABASE_PASSWORD,
        user=DATABASE_USER,
        dbname=DATABASE_NAME
    )

try : 
    connection = get_connection()
    with connection.cursor() as cursor:
        cursor.execute("""
        SELECT * FROM users;""")
        return cursor.fetchall()

except Exception as error : 
    if connection:
        connection.rollback()

    print(error)

    return None 

finally:
    if connection :
         connection.close()