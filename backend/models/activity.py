
from datetime import datetime, timezone

from sqlalchemy import (
    Integer,
    String,
    DateTime,
    ForeignKey
)
from sqlalchemy.orm import Mapped, mapped_column

from backend.database import Base


class ActivityHistory(Base):

    __tablename__ = "activity_history"

    # Unique activity ID
    activity_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    # Referee who performed the action
    referee_id: Mapped[int] = mapped_column(
        ForeignKey("referees.referee_id"),
        nullable=False
    )

    # Team associated with the action
    team_id: Mapped[int] = mapped_column(
        ForeignKey("teams.team_id"),
        nullable=False
    )

    # Description of the action
    action: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    # When the action happened
    timestamp: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )
