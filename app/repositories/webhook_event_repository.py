from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.webhook_event import WebhookEvent


class WebhookEventRepository:
    """
    Webhook event repository.
    """

    def __init__(self, db: Session) -> None:
        self.db = db

    def exists(self, event_id: str) -> bool:
        """
        Checks if the event already exists.

        Args:
            event_id: Event ID.

        Returns:
            bool: Result of the check.
        """
        statement = select(WebhookEvent).where(
            WebhookEvent.event_id == event_id,
        )

        return self.db.scalar(statement) is not None

    def create(self, event_id: str) -> WebhookEvent:
        """
        Creates a processed webhook event.

        Args:
            event_id: ID of the event.

        Returns:
            WebhookEvent: Processed webhook event.
        """
        event = WebhookEvent(event_id=event_id)

        self.db.add(event)
        self.db.commit()
        self.db.refresh(event)

        return event
