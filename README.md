# Pipefy Integration API

API desenvolvida em Python com FastAPI para gerenciamento de clientes e simulação de integração com o Pipefy via GraphQL.

## Tecnologias Utilizadas

- Python 3.13
- FastAPI
- SQLAlchemy 2
- PostgreSQL
- Docker
- Docker Compose
- Pytest
- Pydantic
- Poetry

# Arquitetura

O projeto segue separação por camadas:

```text
app/
├── api/
├── clients/
├── core/
├── database/
├── models/
├── repositories/
├── schemas/
├── services/
```

## Responsabilidades

- api: endpoints HTTP
- services: regras de negócio
- repositories: persistência
- models: entidades ORM
- schemas: validação de entrada/saída
- clients: integração GraphQL com Pipefy
- database: configuração do banco
- core: configurações globais

# Como Executar o Projeto

## Pré-requisitos

- Docker
- Docker Compose

## Subindo a aplicação

```bash
docker compose up --build
```

A API ficará disponível em:

```text
http://localhost:8000
```

Swagger:

```text
http://localhost:8000/docs
```

# Banco de Dados

O projeto utiliza PostgreSQL via Docker.

## Credenciais

```env
POSTGRES_USER=admin
POSTGRES_PASSWORD=admin
POSTGRES_DB=mundo_invest
```

Porta exposta:

```text
5433
```

# Fluxo 1 - Criação de Cliente

Endpoint:

```http
POST /clientes
```

## Exemplo de Requisição

```bash
curl -X POST "http://localhost:8000/clientes" \
-H "Content-Type: application/json" \
-d '{
  "cliente_nome": "João Silva",
  "cliente_email": "joao@example.com",
  "tipo_solicitacao": "Atualização cadastral",
  "valor_patrimonio": 300000
}'
```

## Regras Aplicadas

- Validação de campos obrigatórios
- Validação de e-mail
- Persistência em banco
- Status inicial `Aguardando Análise`
- Estruturação da mutation GraphQL `createCard`

# Fluxo 2 - Webhook Pipefy

Endpoint:

```http
POST /webhooks/pipefy/card-updated
```

## Exemplo de Requisição

```bash
curl -X POST "http://localhost:8000/webhooks/pipefy/card-updated" \
-H "Content-Type: application/json" \
-d '{
  "event_id": "evt_123",
  "card_id": "card_456",
  "cliente_email": "joao@example.com",
  "timestamp": "2026-05-18T12:00:00Z"
}'
```

## Regras Aplicadas

- Idempotência via `event_id`
- Busca do cliente por e-mail
- Atualização de status
- Definição de prioridade:
  - `>= 200000 -> prioridade_alta`
  - `< 200000 -> prioridade_normal`
- Estruturação da mutation GraphQL de update do card

# Executando os Testes

## Rodar todos os testes

```bash
poetry run pytest
```

## Rodar com coverage

```bash
poetry run pytest --cov=app
```

# Testes Implementados

- Criação de cliente com sucesso
- Validação de payload
- Validação de e-mail
- Validação de campos obrigatórios
- Processamento de webhook
- Regra de prioridade alta
- Regra de prioridade normal
- Idempotência de webhook
- Cliente inexistente
- Persistência de status
- Persistência de prioridade

# Como Validar os Dados no Banco

Após executar os endpoints:

## Conectar no PostgreSQL usando DBeaver

Host:

```text
localhost
```

Porta:

```text
5433
```

Database:

```text
mundo_invest
```

Usuário:

```text
admin
```

Senha:

```text
admin
```

## Consultas úteis

### Clientes

```sql
SELECT * FROM clients;
```

### Eventos processados

```sql
SELECT * FROM webhook_events;
```

# Visão de Produção (AWS)

Em produção, a arquitetura poderia ser escalada utilizando:

- API Gateway para exposição da API
- AWS Lambda para processamento serverless
- Amazon RDS PostgreSQL para persistência relacional
- DynamoDB para controle de idempotência de eventos
- SQS para desacoplamento do processamento de webhook
- CloudWatch para logs e monitoramento

Fluxo sugerido:

```text
Pipefy -> API Gateway -> Lambda -> SQS -> Worker -> RDS
```
