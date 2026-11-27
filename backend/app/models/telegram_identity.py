
from datetime import datetime

from sqlalchemy import (
    BigInteger,
    DateTime,
    ForeignKey,
    String,
    UniqueConstraint,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.database.session import Base


class TelegramIdentity(Base):
    __tablename__ = "telegram_identities"

    __table_args__ = (
        UniqueConstraint(
            "user_id",
            name="uq_telegram_identity_user",
        ),
        UniqueConstraint(
            "telegram_user_id",
            name="uq_telegram_identity_telegram_user",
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

    telegram_user_id: Mapped[int] = mapped_column(
        BigInteger,
        nullable=False,
    )

    telegram_chat_id: Mapped[int] = mapped_column(
        BigInteger,
        nullable=False,
    )

    telegram_username: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    linked_at: Mapped[datetime] = mapped_column(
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
            f"<TelegramIdentity(id={self.id}, "
            f"user_id={self.user_id}, "
            f"telegram_user_id={self.telegram_user_id})>"
        )
