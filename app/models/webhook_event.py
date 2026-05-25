from sqlalchemy import String
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from app.database.database import Base


class WebhookEvent(Base):
    """
    Representa um evento processado de webhook.

    Attributes:
        id: Identificador interno.
        event_id: ID único do evento.
    """

    __tablename__ = "webhook_events"

    id: Mapped[int] = mapped_column(primary_key=True)

    event_id: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        index=True,
    )
