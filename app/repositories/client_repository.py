from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.client import Client


class ClientRepository:
    """
    Repositório responsável pelas operações de cliente.
    """

    def __init__(self, db: Session) -> None:
        """
        Inicializa o repositório.

        Args:
            db: Sessão do banco.
        """
        self.db = db

    def create(self, client: Client) -> Client:
        """
        Persiste um cliente.

        Args:
            client: Instância do cliente.

        Returns:
            Client: Cliente persistido.
        """
        self.db.add(client)
        self.db.commit()
        self.db.refresh(client)

        return client

    def get_by_email(self, email: str) -> Client | None:
        """
        Busca cliente por email.

        Args:
            email: Email do cliente.

        Returns:
            Client | None: Cliente encontrado.
        """
        statement = select(Client).where(Client.email == email)

        return self.db.scalar(statement)

    def update(self, client: Client) -> Client:
        """
        Atualiza cliente.

        Args:
            client: Cliente atualizado.

        Returns:
            Client: Cliente persistido.
        """
        self.db.commit()
        self.db.refresh(client)

        return client
