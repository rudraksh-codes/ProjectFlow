from datetime import datetime, UTC
from sqlalchemy import  DateTime, Text, ForeignKey, String, func, Index

from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base

class Project(Base):
    __tablename__ = "projects" 

    __table_args__ = (
        Index(
            "idx_project_owners",
            "owner_id" 
        )
    )

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    name: Mapped[str] = mapped_column(
        String(100), 
        nullable=False
    )

    description: Mapped[str | None] = mapped_column(
        Text
    )

    owner_id: Mapped[int] = mapped_column(
        ForeignKey(
            "users.id",
            ondelete="RESTRICT"
        ), 
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default = func.now(),
        onupdate=func.now(),
        nullable=False
    )

    tasks = relationship(
        "Task", 
        back_populates="project"
    )

    owner = relationship(
        "User",
        back_populates="owned_projects"
    )

    members = relationship(
        "ProjectMember",
        back_populates="project",
        cascade="all, delete-orphan"
    )

