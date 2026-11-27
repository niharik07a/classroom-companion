
from datetime import datetime

from sqlalchemy import (
    DateTime,
    ForeignKey,
    String,
    UniqueConstraint,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.database.session import Base


class TeacherProfile(Base):
    __tablename__ = "teacher_profiles"

    __table_args__ = (
        UniqueConstraint(
            "user_id",
            "school_id",
            name="uq_teacher_profile_user_school",
        ),
        UniqueConstraint(
            "school_id",
            "employee_identifier",
            name="uq_teacher_school_employee_identifier",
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

    employee_identifier: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True,
    )

    designation: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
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
            f"<TeacherProfile(id={self.id}, "
            f"user_id={self.user_id}, "
            f"school_id={self.school_id})>"
        )
