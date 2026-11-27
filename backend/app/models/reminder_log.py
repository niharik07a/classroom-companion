
from datetime import datetime

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    String,
    UniqueConstraint,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.database.session import Base


class ReminderLog(Base):
    __tablename__ = "reminder_logs"

    __table_args__ = (
        CheckConstraint(
            "reminder_type IN ('silent', 'blocked', 'deadline', 'overdue')",
            name="ck_reminder_valid_type",
        ),
        CheckConstraint(
            "status IN ('pending', 'sent', 'failed', 'skipped')",
            name="ck_reminder_valid_status",
        ),
        CheckConstraint(
            "attempt_count >= 0",
            name="ck_reminder_attempt_count_nonnegative",
        ),
        UniqueConstraint(
            "assignment_progress_id",
            "reminder_type",
            "scheduled_at",
            name="uq_reminder_progress_type_schedule",
        ),
        Index(
            "ix_reminder_status_scheduled",
            "status",
            "scheduled_at",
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

    reminder_type: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
    )

    status: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default="pending",
        server_default="pending",
        index=True,
    )

    scheduled_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
    )

    sent_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    attempt_count: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0,
        server_default="0",
    )

    last_error: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    def __repr__(self) -> str:
        return (
            f"<ReminderLog(id={self.id}, "
            f"reminder_type='{self.reminder_type}', "
            f"status='{self.status}')>"
        )
