
from datetime import datetime, timezone

from sqlalchemy import String, Boolean, DateTime
from sqlalchemy.orm import Mapped, mapped_column

from backend.database import Base


class Referee(Base):

    __tablename__ = "referees"

    # Unique referee ID
    referee_id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    # Referee username
    username: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False
    )

    # Secure password hash (not the original password)
    password_hash: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    # Account status
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False
    )

    # User role: referee or organizer
    role: Mapped[str] = mapped_column(
        String(20),
        default="referee",
        nullable=False
    )

    # Account creation time
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )
