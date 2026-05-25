from sqlalchemy import Float
from sqlalchemy import String
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from app.database.database import Base


class Client(Base):
    """
   Represents a client of the application.

    Attributes:
        id: Unique identifier.
        name: Client name.
        email: Client email.
        request_type: Request type.
        assets_value: Asset value.
        status: Current client status.
        priority: Client priority.
    """

    __tablename__ = "clients"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(String(255))

    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        index=True,
    )

    request_type: Mapped[str] = mapped_column(String(255))

    assets_value: Mapped[float] = mapped_column(Float)

    status: Mapped[str] = mapped_column(String(100))

    priority: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )
