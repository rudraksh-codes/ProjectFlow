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

    description: Mapped[str | None] = mapped_column(
        Text
    )

    status: Mapped[str] = mapped_column(
        String(30),
        default="todo"
    )

    priority: Mapped[str] = mapped_column(
        String(10),
        default="medium",
        nullable=False 
    )

    due_date: Mapped[date] = mapped_column(
        Date
    )

    project_id: Mapped[int] = mapped_column(
        ForeignKey("projects.id"),
        nullable=False
    )

    assignee_id: Mapped[int | None] = mapped_column(
        ForeignKey(
            "users.id",
            ondelete="SET NULL"
        )
    )

    created_by_id: Mapped[int] = mapped_column(
        ForeignKey(
            "users.id",
            ondelete="RESTRICT"
        ),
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

    created_by = relationship(
        "User",
        back_populates="created_tasks",
        foreign_keys=[created_by_id]
    )

    parent_task_id: Mapped[int | None] = mapped_column(
        Integer,
        ForeignKey(
            "tasks.id",
            ondelete="CASCADE",
        )
    )

    parent = relationship(
        "Task",
        remote_side="Task.id",
        back_populates="subtasks"
    )

    subtasks = relationship(
        "Task",
        back_populates="parent",
        cascade="all, delete-orphan"
    )