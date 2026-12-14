
from datetime import datetime, timezone

from sqlalchemy import String, Boolean, DateTime
from sqlalchemy.orm import Mapped, mapped_column

from backend.database import Base


class Team(Base):

    # Database table name
    __tablename__ = "teams"

    # Unique ID for every team
    team_id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    # Team name
    team_name: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False
    )

    # Whether the team is participating
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False
    )

    # When the team was registered
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )
