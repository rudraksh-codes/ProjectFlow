from datetime import datetime, UTC

from sqlalchemy import Boolean, String, DateTime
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

    role: Mapped[str] = mapped_column(
        String(50),
        default="member",
        nullable=False
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(UTC)
    )

    owned_projects = relationship(
        "Project", #name of python model
        back_populates="owner" #project.owner is true as well, with user.projects
    )

    assigned_tasks = relationship(
        "Task", #user.tasks will be queried
        back_populates="assignee" #task.assignee will also be queried
    )

    comments = relationship(
        "Comment", #user.comments will be queried
        back_populates="user" #comment.user will also be queried
    )

    