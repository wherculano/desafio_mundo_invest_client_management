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
    Serviço responsável pelo processamento do webhook.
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
        Processa webhook do Pipefy.

        Args:
            payload: Payload do webhook.

        Returns:
            dict[str, str]: Resultado do processamento.
        """
        if self.webhook_repository.exists(payload.event_id):
            raise HTTPException(
                status_code=HTTP_409_CONFLICT,
                detail="Webhook already processed.",
            )

        client = self.client_repository.get_by_email(
            payload.cliente_email,
        )

        if client is None:
            raise HTTPException(
                status_code=HTTP_404_NOT_FOUND,
                detail="Client not found.",
            )

        priority = (
            "prioridade_alta"
            if client.assets_value >= 200_000
            else "prioridade_normal"
        )

        client.priority = priority
        client.status = "Processado"

        self.client_repository.update(client)

        self.webhook_repository.create(payload.event_id)

        self.pipefy_client.build_update_card_mutation(
            card_id=payload.card_id,
            status=client.status,
            priority=priority,
        )

        return {"message": "Webhook processed successfully."}
