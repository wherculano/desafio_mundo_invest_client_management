from datetime import datetime

from pydantic import BaseModel
from pydantic import EmailStr


class PipefyWebhookSchema(BaseModel):
    """
    Pipefy webhook schema.
    """

    event_id: str
    card_id: str
    cliente_email: EmailStr
    timestamp: datetime
