from datetime import datetime

from pydantic import BaseModel
from pydantic import EmailStr


class PipefyWebhookSchema(BaseModel):
    """
    Schema do webhook do Pipefy.
    """

    event_id: str
    card_id: str
    cliente_email: EmailStr
    timestamp: datetime
