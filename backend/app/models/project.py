from datetime import datetime, UTC
from sqlalchemy import  DateTime, Text, ForeignKey, String

from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base

class Project(Base):
    __tablename__ = "projects" 

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    name: Mapped[str] = mapped_column(
        String(100), 
        nullable=False
    )

    description: Mapped[str] = mapped_column(
        Text, 
        nullable=False
    )

    owner_id: Mapped[int] = mapped_column(
        ForeignKey("user.id"), 
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=datetime.now(UTC)
    )

    owner = relationship(
        "User",
        back_populates="owned_projects"
    )

    tasks = relationship(
        "Task", 
        back_populates="project"
    )

    