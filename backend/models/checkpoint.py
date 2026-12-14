
from datetime import datetime, timezone

from sqlalchemy import (
    Boolean,
    DateTime,
    ForeignKey,
    Integer,
    UniqueConstraint
)
from sqlalchemy.orm import Mapped, mapped_column

from backend.database import Base


class Checkpoint(Base):

    __tablename__ = "checkpoints"

    # A team cannot have duplicate checkpoint numbers
    __table_args__ = (
        UniqueConstraint(
            "team_id",
            "checkpoint_number",
            name="unique_team_checkpoint"
        ),
    )

    # Unique checkpoint record ID
    checkpoint_id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    # Connect checkpoint to its team
    team_id: Mapped[int] = mapped_column(
        ForeignKey("teams.team_id"),
        nullable=False
    )

    # Checkpoint number: 1, 2, 3, 4 or 5
    checkpoint_number: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    # Whether this checkpoint is completed
    is_completed: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False
    )

    # When the checkpoint was completed
    completed_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )
