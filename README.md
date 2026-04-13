# rest2smtp

API simples para envio de e-mails via SMTP (Hostinger), usando FastAPI.

## Recursos
- Envio de e-mail em HTML
- Anexos via base64
- Autenticação simples via `X-API-Key` (opcional)
- Documentação automática do FastAPI (Swagger UI e ReDoc)

## Requisitos
- Python 3.10+

## Configuração
Crie seu `.env` a partir do exemplo:

```bash
cp .env.example .env
```

Edite as variáveis principais:
- `APP_PORT`
- `SMTP_HOST`, `SMTP_PORT`
- `SMTP_USERNAME`, `SMTP_PASSWORD`
- `DEFAULT_FROM` (opcional)
- `API_KEY` (opcional)

## Instalação

```bash
pip install -r requirements.txt
```

## Executar

```bash
uvicorn app.main:app --host 0.0.0.0 --port ${APP_PORT:-8000}
```

## Documentação (Swagger)
- Swagger UI: `http://localhost:${APP_PORT:-8000}/docs`
- ReDoc: `http://localhost:${APP_PORT:-8000}/redoc`
- OpenAPI JSON: `http://localhost:${APP_PORT:-8000}/openapi.json`

Também há um arquivo estático em `docs/swagger.yaml` para referência offline.

## Endpoints

### `GET /health`
Health check simples.

**Response**
```json
{ "status": "ok" }
```

### `POST /send`
Envia e-mail com HTML e anexos.

**Header (opcional)**
- `X-API-Key`: necessário se `API_KEY` estiver definido no `.env`.

**Body (exemplo)**
```json
{
  "from_email": "app@cirene.com.br",
  "to": ["destino@exemplo.com"],
  "subject": "Teste",
  "html": "<h1>Olá</h1>",
  "attachments": [
    {
      "filename": "arquivo.pdf",
      "content_base64": "BASE64_AQUI",
      "mime_type": "application/pdf"
    }
  ]
}
```

**Response**
```json
{ "ok": true }
```

## Docker

```bash
docker compose up --build
```

Para trocar a porta do container e a porta publicada no host, altere `APP_PORT` no `.env`.
