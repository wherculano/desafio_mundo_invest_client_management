from fastapi import FastAPI

from app.api.v1.endpoints.clients import router as clients_router
from app.api.v1.endpoints.webhook import router as webhook_router
from app.database.database import Base
from app.database.database import engine

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Mundo Invest API",
    version="1.0.0",
)

app.include_router(clients_router)
app.include_router(webhook_router)


@app.get("/health")
def healthcheck() -> dict[str, str]:
    """
    Endpoint de verificação de saúde.

    Returns:
        dict[str, str]: Status da aplicação.
    """
    return {"status": "ok"}
