from app.clients.pipefy_client import PipefyClient
from app.models.client import Client
from app.repositories.client_repository import ClientRepository
from app.schemas.client import ClientCreateSchema


class ClientService:
    """
    Service responsible for the client's business rules.
    """

    def __init__(
        self,
        repository: ClientRepository,
        pipefy_client: PipefyClient,
    ) -> None:
        self.repository = repository
        self.pipefy_client = pipefy_client

    def create_client(
        self,
        payload: ClientCreateSchema,
    ) -> Client:
        """
        Creates a client and assembles a GraphQL mutation.

        Args:
            Payload: Client data.

        Returns:
            Client: Created client.
        """
        client = Client(
            name=payload.cliente_nome,
            email=payload.cliente_email,
            request_type=payload.tipo_solicitacao,
            assets_value=payload.valor_patrimonio,
            status="Aguardando Análise",
            priority=None,
        )

        created_client = self.repository.create(client)
        self.repository.db.commit()

        self.pipefy_client.build_create_card_mutation(
            name=created_client.name,
            email=created_client.email,
            assets_value=created_client.assets_value,
        )

        return created_client
