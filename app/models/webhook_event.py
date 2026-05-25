from sqlalchemy import String
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from app.database.database import Base


class WebhookEvent(Base):
    """
    Represents a processed webhook event.

    Attributes:
        id: Internal identifier.
        event_id: Unique event ID.
    """

    __tablename__ = "webhook_events"

    id: Mapped[int] = mapped_column(primary_key=True)

    event_id: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        index=True,
    )
