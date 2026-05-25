from pydantic import BaseModel
from pydantic import ConfigDict
from pydantic import EmailStr


class ClientCreateSchema(BaseModel):
    """
    Client creation schema.
    """

    cliente_nome: str
    cliente_email: EmailStr
    tipo_solicitacao: str
    valor_patrimonio: float


class ClientResponseSchema(BaseModel):
    """
    Client response schema.
    """

    id: int
    name: str
    email: str
    request_type: str
    assets_value: float
    status: str
    priority: str | None

    model_config = ConfigDict(from_attributes=True)
