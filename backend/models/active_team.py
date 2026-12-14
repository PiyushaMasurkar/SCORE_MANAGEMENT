
from datetime import datetime, timezone

from sqlalchemy import (
    Integer,
    DateTime,
    ForeignKey,
    UniqueConstraint,
    CheckConstraint
)
from sqlalchemy.orm import Mapped, mapped_column

from backend.database import Base


class ActiveTeam(Base):

    __tablename__ = "active_team"

    # Only one global active-team record is allowed
    __table_args__ = (
        CheckConstraint(
            "active_team_id = 1",
            name="single_active_team_record"
        ),
        UniqueConstraint(
            "team_id",
            name="unique_active_team"
        ),
    )

    # Fixed ID: always 1
    active_team_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    # Currently selected team
    team_id: Mapped[int] = mapped_column(
        ForeignKey("teams.team_id"),
        nullable=False
    )

    # Referee who selected the team
    updated_by: Mapped[int] = mapped_column(
        ForeignKey("referees.referee_id"),
        nullable=False
    )

    # Time of last selection
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False
    )
