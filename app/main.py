from fastapi import FastAPI, Header, HTTPException
from .config import settings
from .models import SendEmailRequest
from .mailer import send_email

app = FastAPI(title="Email API (Hostinger SMTP)", version="1.0.0")


def _require_api_key(x_api_key: str | None):
    if not settings.api_key:
        return  # sem proteção se não setar API_KEY
    if not x_api_key or x_api_key != settings.api_key:
        raise HTTPException(status_code=401, detail="Unauthorized")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/send")
def send(payload: SendEmailRequest, x_api_key: str | None = Header(default=None, alias="X-API-Key")):
    _require_api_key(x_api_key)
    try:
        send_email(payload)
        return {"ok": True}
    except Exception as e:
        # Em produção, você pode logar detalhes internamente e retornar msg genérica.
        raise HTTPException(status_code=400, detail=str(e))
