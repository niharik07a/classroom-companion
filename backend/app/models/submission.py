
from datetime import datetime
from typing import Any

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Index,
    JSON,
    String,
    Text,
    UniqueConstraint,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.database.session import Base


class Submission(Base):
    __tablename__ = "submissions"

    __table_args__ = (
        CheckConstraint(
            "content_text IS NOT NULL OR attachments IS NOT NULL",
            name="ck_submission_has_content_or_attachment",
        ),
        UniqueConstraint(
            "idempotency_key",
            name="uq_submission_idempotency_key",
        ),
        Index(
            "ix_submission_progress_created",
            "assignment_progress_id",
            "created_at",
        ),
    )

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True,
    )

    assignment_progress_id: Mapped[int] = mapped_column(
        ForeignKey("assignment_progress.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    submitted_by_user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )

    content_text: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    attachments: Mapped[list[dict[str, Any]] | None] = mapped_column(
        JSON,
        nullable=True,
    )

    idempotency_key: Mapped[str | None] = mapped_column(
        String(150),
        nullable=True,
    )

    submitted_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    def __repr__(self) -> str:
        return (
            f"<Submission(id={self.id}, "
            f"assignment_progress_id={self.assignment_progress_id}, "
            f"submitted_by_user_id={self.submitted_by_user_id})>"
        )
