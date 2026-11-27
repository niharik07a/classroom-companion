
from datetime import datetime

from sqlalchemy import (
    Boolean,
    DateTime,
    ForeignKey,
    String,
    UniqueConstraint,
    false,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.database.session import Base


class StudentProfile(Base):
    __tablename__ = "student_profiles"

    __table_args__ = (
        UniqueConstraint(
            "user_id",
            "school_id",
            name="uq_student_profile_user_school",
        ),
        UniqueConstraint(
            "school_id",
            "student_identifier",
            name="uq_student_school_identifier",
        ),
    )

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True,
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    school_id: Mapped[int] = mapped_column(
        ForeignKey("schools.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    student_identifier: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True,
    )

    telegram_linked: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        server_default=false(),
        nullable=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )

    def __repr__(self) -> str:
        return (
            f"<StudentProfile(id={self.id}, "
            f"user_id={self.user_id}, "
            f"school_id={self.school_id})>"
        )
