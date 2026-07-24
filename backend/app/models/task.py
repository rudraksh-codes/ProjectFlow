from datetime import date

from sqlalchemy import ForeignKey, Integer, String, Text, Date
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base

class Task(Base):
    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    title: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    description: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    status: Mapped[str] = mapped_column(
        String(30),
        default="todo"
    )

    priority: Mapped[int] = mapped_column(
        Integer,
        default=3
    )

    due_date: Mapped[date] = mapped_column(
        Date
    )

    project_id: Mapped[int] = mapped_column(
        ForeignKey("projects.id"),
        nullable=False
    )

    assignee_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False
    )

    project = relationship(
        "Project",
        back_populates="tasks"
    )

    assignee = relationship(
        "User",
        back_populates="assigned_tasks"
    )

    comments = relationship(
        "Comment",
        back_populates="task"
    )

    attachments = relationship(
        "Attachment",
        back_populates="task"
    )