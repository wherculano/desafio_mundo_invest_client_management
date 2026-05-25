from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.clients.pipefy_client import PipefyClient
from app.database.dependencies import get_db
from app.repositories.client_repository import ClientRepository
from app.schemas.client import ClientCreateSchema
from app.schemas.client import ClientResponseSchema
from app.services.client_service import ClientService

router = APIRouter(prefix="/clientes", tags=["Clientes"])


@router.post(
    "",
    response_model=ClientResponseSchema,
)
def create_client(
    payload: ClientCreateSchema,
    db: Session = Depends(get_db),
) -> ClientResponseSchema:
    """
    Endpoint de criação de cliente.

    Args:
        payload: Payload de criação.
        db: Sessão do banco.

    Returns:
        ClientResponseSchema: Cliente criado.
    """
    repository = ClientRepository(db)

    service = ClientService(
        repository=repository,
        pipefy_client=PipefyClient(),
    )

    client = service.create_client(payload)

    return ClientResponseSchema.model_validate(client)
