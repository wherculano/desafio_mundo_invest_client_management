# tests/test_create_client.py

import pytest


def test_create_client_success(client) -> None:
    """
    It should create a client successfully.
    """
    payload = {
        "cliente_nome": "João Silva",
        "cliente_email": "joao@example.com",
        "tipo_solicitacao": "Atualização cadastral",
        "valor_patrimonio": 300000,
    }

    response = client.post(
        "/clientes",
        json=payload,
    )

    assert response.status_code == 200

    data = response.json()

    assert data["name"] == payload["cliente_nome"]
    assert data["email"] == payload["cliente_email"]
    assert data["request_type"] == payload["tipo_solicitacao"]
    assert data["assets_value"] == payload["valor_patrimonio"]

    assert data["status"] == "Aguardando Análise"
    assert data["priority"] is None


@pytest.mark.parametrize(
    "missing_field",
    [
        "cliente_nome",
        "cliente_email",
        "tipo_solicitacao",
        "valor_patrimonio",
    ],
)
def test_create_client_missing_required_fields(
    client,
    missing_field,
) -> None:
    """
    It should return an error when a required field is missing.
    """
    payload = {
        "cliente_nome": "João Silva",
        "cliente_email": "joao@example.com",
        "tipo_solicitacao": "Atualização cadastral",
        "valor_patrimonio": 300000,
    }

    payload.pop(missing_field)

    response = client.post(
        "/clientes",
        json=payload,
    )

    assert response.status_code == 422


def test_create_client_invalid_email(client) -> None:
    """
    It should return an error for invalid email.
    """
    payload = {
        "cliente_nome": "João Silva",
        "cliente_email": "email-invalido",
        "tipo_solicitacao": "Atualização cadastral",
        "valor_patrimonio": 300000,
    }

    response = client.post(
        "/clientes",
        json=payload,
    )

    assert response.status_code == 422


def test_create_client_invalid_assets_value_type(
    client,
) -> None:
    """
    It should return an error for invalid assets value type.
    """
    payload = {
        "cliente_nome": "João Silva",
        "cliente_email": "joao@example.com",
        "tipo_solicitacao": "Atualização cadastral",
        "valor_patrimonio": "abc",
    }

    response = client.post(
        "/clientes",
        json=payload,
    )

    assert response.status_code == 422
