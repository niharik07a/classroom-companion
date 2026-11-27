
from datetime import datetime

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Index,
    String,
    UniqueConstraint,
    func,
    text,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.database.session import Base


class Membership(Base):
    __tablename__ = "memberships"

    __table_args__ = (
        CheckConstraint(
            "role IN ('coordinator', 'teacher', 'student')",
            name="ck_membership_valid_role",
        ),
        CheckConstraint(
            "(role = 'coordinator' AND classroom_id IS NULL) OR "
            "(role IN ('teacher', 'student') AND classroom_id IS NOT NULL)",
            name="ck_membership_role_class",
        ),
        UniqueConstraint(
            "user_id",
            "school_id",
            "classroom_id",
            "role",
            name="uq_user_school_class_role",
        ),
        Index(
            "uq_school_coordinator",
            "user_id",
            "school_id",
            unique=True,
            sqlite_where=text("role = 'coordinator'"),
            postgresql_where=text("role = 'coordinator'"),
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

    classroom_id: Mapped[int | None] = mapped_column(
        ForeignKey("classes.id", ondelete="CASCADE"),
        nullable=True,
        index=True,
    )

    role: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )

    is_active: Mapped[bool] = mapped_column(
        default=True,
        nullable=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    def __repr__(self) -> str:
        return (
            f"<Membership(user_id={self.user_id}, "
            f"school_id={self.school_id}, role='{self.role}')>"
        )
