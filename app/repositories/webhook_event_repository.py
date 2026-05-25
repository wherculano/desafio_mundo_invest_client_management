from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.webhook_event import WebhookEvent


class WebhookEventRepository:
    """
    Repositório de eventos webhook.
    """

    def __init__(self, db: Session) -> None:
        self.db = db

    def exists(self, event_id: str) -> bool:
        """
        Verifica se evento já existe.

        Args:
            event_id: ID do evento.

        Returns:
            bool: Resultado da verificação.
        """
        statement = select(WebhookEvent).where(
            WebhookEvent.event_id == event_id,
        )

        return self.db.scalar(statement) is not None

    def create(self, event_id: str) -> WebhookEvent:
        """
        Cria evento processado.

        Args:
            event_id: ID do evento.

        Returns:
            WebhookEvent: Evento persistido.
        """
        event = WebhookEvent(event_id=event_id)

        self.db.add(event)
        self.db.commit()
        self.db.refresh(event)

        return event
