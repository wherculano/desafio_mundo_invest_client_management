from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.clients.pipefy_client import PipefyClient
from app.database.dependencies import get_db
from app.repositories.client_repository import ClientRepository
from app.repositories.webhook_event_repository import (
    WebhookEventRepository,
)
from app.schemas.webhook import PipefyWebhookSchema
from app.services.webhook_service import WebhookService

router = APIRouter(
    prefix="/webhooks/pipefy",
    tags=["Webhook"],
)


@router.post("/card-updated")
def process_webhook(
    payload: PipefyWebhookSchema,
    db: Session = Depends(get_db),
) -> dict[str, str]:
    """
    Endpoint de processamento de webhook.

    Args:
        payload: Payload do webhook.
        db: Sessão do banco.

    Returns:
        dict[str, str]: Resultado do processamento.
    """
    service = WebhookService(
        client_repository=ClientRepository(db),
        webhook_repository=WebhookEventRepository(db),
        pipefy_client=PipefyClient(),
    )

    return service.process_webhook(payload)
