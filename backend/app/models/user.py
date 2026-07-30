from datetime import datetime, UTC

from sqlalchemy import Boolean, String, DateTime, func, VARCHAR
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class User(Base) : 
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
        )

    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False
    )

    hashed_password: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    full_name: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    role: Mapped[str] = mapped_column(
        String(20),
        default="member",
        nullable=False
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(), #this is python dependent
        nullable=False
    )

    owned_projects = relationship(
        "ProjectMember", #name of python model
        back_populates="user", 
        cascade="all, delete-orphan"
    )
    
    project_memberships = relationship(
        "ProjectMember",
        back_populates="user",
        cascade="all, delete-orphan"
    )

    created_tasks = relationship(
        "Task",
        foreign_keys="Task.created_by_id",
        back_populates="created_by"
    )

    assigned_tasks = relationship(
        "Task",
        foreign_keys="Task.assignee_id",
        back_populates="assignee"
    )

    comments = relationship(
        "Comment",
        back_populates="user"
    )

    uploaded_attachments = relationship(
        "Attachment",
        back_populates="uploaded_by"
    )

    # conversations = relationship(
    #     "Conversation,
    #     back_populates="user"
    # )

