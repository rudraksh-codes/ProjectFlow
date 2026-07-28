from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase): #crreated one orm base! Base.metadata
    """
    Base class for all SQLAlchemy ORM models.

    Every model inherits from Base so SQLAlchemy
    knows which classes represent database tables.
    """
    pass


