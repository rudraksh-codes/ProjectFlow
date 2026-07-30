from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class Attachment(Base):
    __tablename__ = "attachments"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    filename : Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    file_path : Mapped[str] = mapped_column(
        String(500),
        nullable=False 
    )

    task_id: Mapped[str] = mapped_column(
        ForeignKey("tasks.id"),
        nullable=False
    )

    task = relationship(
        "Task",
        back_populates="attachments"
    )

    