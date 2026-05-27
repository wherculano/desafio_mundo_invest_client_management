from fastapi import HTTPException
from starlette.status import HTTP_409_CONFLICT
from starlette.status import HTTP_404_NOT_FOUND

from app.clients.pipefy_client import PipefyClient
from app.repositories.client_repository import ClientRepository
from app.repositories.webhook_event_repository import (
    WebhookEventRepository,
)
from app.schemas.webhook import PipefyWebhookSchema


class WebhookService:
    """
    Service responsible for processing the webhook.
    """

    def __init__(
        self,
        client_repository: ClientRepository,
        webhook_repository: WebhookEventRepository,
        pipefy_client: PipefyClient,
    ) -> None:
        self.client_repository = client_repository
        self.webhook_repository = webhook_repository
        self.pipefy_client = pipefy_client

    def process_webhook(
        self,
        payload: PipefyWebhookSchema,
    ) -> dict[str, str]:
        """
        Processes Pipefy webhook.

        Args:
            payload: Webhook payload.

        Returns:
            dict[str, str]: Processing result.
        """

        existing_event = (
            self.webhook_repository.exists(
                payload.event_id,
            )
        )

        if existing_event:
            raise HTTPException(
                status_code=HTTP_409_CONFLICT,
                detail="Webhook already processed.",
            )

        client = self.client_repository.get_by_email(
            payload.cliente_email,
        )

        if not client:
            raise HTTPException(
                status_code=HTTP_404_NOT_FOUND,
                detail="Client not found.",
            )

        priority = (
            "prioridade_alta"
            if client.assets_value >= 200_000
            else "prioridade_normal"
        )

        client.status = "Processado"
        client.priority = priority

        self.webhook_repository.create(payload.event_id)

        self.client_repository.db.commit()

        status_mutation = (
            self.pipefy_client.build_update_card_mutation(
                card_id=payload.card_id,
                field_id="status",
                value=client.status,
            )
        )

        priority_mutation = (
            self.pipefy_client.build_update_card_mutation(
                card_id=payload.card_id,
                field_id="priority",
                value=client.priority,
            )
        )

        return {
            "message": "Webhook processado com sucesso.",
            "status_mutation": str(status_mutation),
            "priority_mutation": str(priority_mutation),
        }
