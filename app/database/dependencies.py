from collections.abc import Generator

from sqlalchemy.orm import Session

from app.database.database import SessionLocal


def get_db() -> Generator[Session, None, None]:
    """
    Cria uma sessão do banco de dados para cada request.

    Yields:
        Session: Sessão ativa do banco.
    """
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()