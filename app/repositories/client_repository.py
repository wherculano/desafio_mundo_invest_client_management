from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.client import Client


class ClientRepository:
    """
    Repositório responsável pelas operações de cliente.
    """

    def __init__(self, db: Session) -> None:
        """
        Initializes the repository.

        Args:
            db: Database session.
        """
        self.db = db

    def create(self, client: Client) -> Client:
        """
       Persist a client.

        Args:
            client: Client instance.

        Returns:
            Client: Persisted client.
        """
        self.db.add(client)
        self.db.flush()
        self.db.refresh(client)

        return client

    def get_by_email(self, email: str) -> Client | None:
        """
        Search for client by email.

        Args:
            email: Client's email address.

        Returns:
            Client | None: Client found.
        """
        statement = select(Client).where(Client.email == email)

        return self.db.scalar(statement)

    def update(self, client: Client) -> Client:
        """
        Update client.

        Args:
            Client: Client updated.

        Returns:
            Client: Client persisted.
        """
        self.db.add(client)
        self.db.flush()
        self.db.refresh(client)

        return client
