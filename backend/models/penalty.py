
from datetime import datetime, timezone

from sqlalchemy import (
    String,
    Integer,
    DateTime,
    ForeignKey,
    CheckConstraint
)
from sqlalchemy.orm import Mapped, mapped_column

from backend.database import Base


class Penalty(Base):

    __tablename__ = "penalties"

    # Penalty ID
    penalty_id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    # Team receiving the penalty
    team_id: Mapped[int] = mapped_column(
        ForeignKey("teams.team_id"),
        nullable=False
    )

    # Reason for the penalty
    description: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    # Number of penalty points
    penalty_points: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    # Time when the penalty was added
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    # Penalty points must be greater than zero
    __table_args__ = (
        CheckConstraint(
            "penalty_points > 0",
            name="positive_penalty_points"
        ),
    )
