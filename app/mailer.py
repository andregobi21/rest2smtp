import base64
import mimetypes
import smtplib
import ssl
from email.message import EmailMessage
from email.utils import formataddr, parseaddr

from .config import settings
from .models import SendEmailRequest


def _guess_mime(filename: str, provided: str | None) -> str:
    if provided and "/" in provided:
        return provided
    guessed, _ = mimetypes.guess_type(filename)
    return guessed or "application/octet-stream"


def _format_from(from_email: str, from_name: str | None) -> str:
    # garante email puro para o addr-spec
    _, email_only = parseaddr(from_email)
    display = (from_name or "").strip()
    if display:
        return formataddr((display, email_only))
    return email_only


def build_message(payload: SendEmailRequest, resolved_from_email: str) -> EmailMessage:
    msg = EmailMessage()

    # nome do remetente:
    # 1) se quiser mandar via JSON no futuro, dá pra adicionar campo from_name no model
    # 2) por enquanto usa DEFAULT_FROM_NAME do .env
    from_header = _format_from(resolved_from_email, settings.default_from_name)
    msg["From"] = from_header

    msg["To"] = ", ".join([str(x) for x in payload.to])
    msg["Subject"] = payload.subject

    msg.set_content("Seu cliente de e-mail não suporta HTML.")
    msg.add_alternative(payload.html, subtype="html")

    if payload.attachments:
        for att in payload.attachments:
            raw = base64.b64decode(att.content_base64, validate=True)
            mime = _guess_mime(att.filename, att.mime_type)
            maintype, subtype = mime.split("/", 1)
            msg.add_attachment(raw, maintype=maintype, subtype=subtype, filename=att.filename)

    return msg


def send_email(payload: SendEmailRequest) -> None:
    resolved_from_email = str(payload.from_email) if payload.from_email else (settings.default_from or settings.smtp_username)
    if not resolved_from_email:
        raise ValueError("Remetente ausente. Informe from_email no JSON ou DEFAULT_FROM no .env.")

    msg = build_message(payload, resolved_from_email)

    if settings.smtp_use_ssl:
        context = ssl.create_default_context()
        with smtplib.SMTP_SSL(settings.smtp_host, settings.smtp_port, timeout=settings.smtp_timeout_seconds, context=context) as server:
            server.login(settings.smtp_username, settings.smtp_password)
            server.send_message(msg)
        return

    with smtplib.SMTP(settings.smtp_host, settings.smtp_port, timeout=settings.smtp_timeout_seconds) as server:
        server.ehlo()
        if settings.smtp_use_starttls:
            context = ssl.create_default_context()
            server.starttls(context=context)
            server.ehlo()
        server.login(settings.smtp_username, settings.smtp_password)
        server.send_message(msg)
