from app.models.client import Client


def test_webhook_sets_high_priority(client) -> None:
    """
    It should set high priority (prioridade_alta).
    """
    client.post(
        "/clientes",
        json={
            "cliente_nome": "João",
            "cliente_email": "joao@example.com",
            "tipo_solicitacao": "Teste",
            "valor_patrimonio": 300000,
        },
    )

    response = client.post(
        "/webhooks/pipefy/card-updated",
        json={
            "event_id": "evt_1",
            "card_id": "card_1",
            "cliente_email": "joao@example.com",
            "timestamp": "2026-05-18T12:00:00Z",
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == (
        "Webhook processado com sucesso."
    )

    assert "status_mutation" in data
    assert "priority_mutation" in data

    assert "prioridade_alta" in (
        data["priority_mutation"]
    )

    assert "Processado" in (
        data["status_mutation"]
    )


def test_webhook_sets_normal_priority(client) -> None:
    """
    It should set normal priority (prioridade_normal).
    """
    client.post(
        "/clientes",
        json={
            "cliente_nome": "Maria",
            "cliente_email": "maria@example.com",
            "tipo_solicitacao": "Teste",
            "valor_patrimonio": 1000,
        },
    )

    response = client.post(
        "/webhooks/pipefy/card-updated",
        json={
            "event_id": "evt_2",
            "card_id": "card_2",
            "cliente_email": "maria@example.com",
            "timestamp": "2026-05-18T12:00:00Z",
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert "prioridade_normal" in (
        data["priority_mutation"]
    )


def test_webhook_duplicate_event(client) -> None:
    """
    It should not process duplicated webhook.
    """
    payload = {
        "event_id": "evt_dup",
        "card_id": "card_1",
        "cliente_email": "joao@example.com",
        "timestamp": "2026-05-18T12:00:00Z",
    }

    client.post(
        "/clientes",
        json={
            "cliente_nome": "João",
            "cliente_email": "joao@example.com",
            "tipo_solicitacao": "Teste",
            "valor_patrimonio": 300000,
        },
    )

    first_response = client.post(
        "/webhooks/pipefy/card-updated",
        json=payload,
    )

    second_response = client.post(
        "/webhooks/pipefy/card-updated",
        json=payload,
    )

    assert first_response.status_code == 200
    assert second_response.status_code == 409

    assert second_response.json()["detail"] == (
        "Webhook already processed."
    )


def test_webhook_client_not_found(client) -> None:
    """
    It should return an error when the client does not exist.
    """
    response = client.post(
        "/webhooks/pipefy/card-updated",
        json={
            "event_id": "evt_not_found",
            "card_id": "card_1",
            "cliente_email": "naoexiste@example.com",
            "timestamp": "2026-05-18T12:00:00Z",
        },
    )

    assert response.status_code == 404

    assert response.json()["detail"] == (
        "Client not found."
    )


def test_webhook_invalid_email(client) -> None:
    """
    It should return an error for invalid email.
    """
    response = client.post(
        "/webhooks/pipefy/card-updated",
        json={
            "event_id": "evt_invalid",
            "card_id": "card_1",
            "cliente_email": "email-invalido",
            "timestamp": "2026-05-18T12:00:00Z",
        },
    )

    assert response.status_code == 422


def test_webhook_missing_event_id(client) -> None:
    """
    It should return an error when event_id is missing.
    """
    response = client.post(
        "/webhooks/pipefy/card-updated",
        json={
            "card_id": "card_1",
            "cliente_email": "joao@example.com",
            "timestamp": "2026-05-18T12:00:00Z",
        },
    )

    assert response.status_code == 422


def test_webhook_updates_client_status(
    client,
    db_session,
) -> None:
    """
    It should update client status to Processado.
    """
    client.post(
        "/clientes",
        json={
            "cliente_nome": "Carlos",
            "cliente_email": "carlos@example.com",
            "tipo_solicitacao": "Teste",
            "valor_patrimonio": 500000,
        },
    )

    response = client.post(
        "/webhooks/pipefy/card-updated",
        json={
            "event_id": "evt_status",
            "card_id": "card_status",
            "cliente_email": "carlos@example.com",
            "timestamp": "2026-05-18T12:00:00Z",
        },
    )

    assert response.status_code == 200

    persisted_client = (
        db_session.query(Client)
        .filter_by(email="carlos@example.com")
        .first()
    )

    assert persisted_client is not None
    assert persisted_client.status == "Processado"


def test_webhook_persists_high_priority(
    client,
    db_session,
) -> None:
    """
    It should persist high priority in database.
    """
    client.post(
        "/clientes",
        json={
            "cliente_nome": "Ana",
            "cliente_email": "ana@example.com",
            "tipo_solicitacao": "Teste",
            "valor_patrimonio": 500000,
        },
    )

    response = client.post(
        "/webhooks/pipefy/card-updated",
        json={
            "event_id": "evt_priority",
            "card_id": "card_priority",
            "cliente_email": "ana@example.com",
            "timestamp": "2026-05-18T12:00:00Z",
        },
    )

    assert response.status_code == 200

    persisted_client = db_session.query(Client).filter_by(
        email="ana@example.com",
    ).first()

    assert persisted_client is not None

    assert persisted_client.priority == (
        "prioridade_alta"
    )

    db_session.close()


def test_webhook_persists_normal_priority(
    client,
    db_session,
) -> None:
    """
    It should persist normal priority in database.
    """
    client.post(
        "/clientes",
        json={
            "cliente_nome": "Pedro",
            "cliente_email": "pedro@example.com",
            "tipo_solicitacao": "Teste",
            "valor_patrimonio": 1000,
        },
    )

    response = client.post(
        "/webhooks/pipefy/card-updated",
        json={
            "event_id": "evt_normal",
            "card_id": "card_normal",
            "cliente_email": "pedro@example.com",
            "timestamp": "2026-05-18T12:00:00Z",
        },
    )

    assert response.status_code == 200

    persisted_client = db_session.query(Client).filter_by(
        email="pedro@example.com",
    ).first()

    assert persisted_client is not None

    assert persisted_client.priority == (
        "prioridade_normal"
    )

    db_session.close()


def test_webhook_returns_graphql_mutations(
    client,
) -> None:
    """
    It should return GraphQL mutations.
    """
    client.post(
        "/clientes",
        json={
            "cliente_nome": "Lucas",
            "cliente_email": "lucas@example.com",
            "tipo_solicitacao": "Teste",
            "valor_patrimonio": 300000,
        },
    )

    response = client.post(
        "/webhooks/pipefy/card-updated",
        json={
            "event_id": "evt_graphql",
            "card_id": "card_graphql",
            "cliente_email": "lucas@example.com",
            "timestamp": "2026-05-18T12:00:00Z",
        },
    )

    data = response.json()

    assert "mutation UpdateCardField" in (
        data["status_mutation"]
    )

    assert "mutation UpdateCardField" in (
        data["priority_mutation"]
    )
