from pydantic import BaseModel, Field, EmailStr
from typing import List, Optional


class AttachmentIn(BaseModel):
    filename: str = Field(..., min_length=1, max_length=255)
    content_base64: str = Field(..., min_length=1, description="Conteúdo do arquivo em base64 (sem data URI).")
    mime_type: Optional[str] = Field(default=None, description="Ex: application/pdf, image/png, etc.")


class SendEmailRequest(BaseModel):
    from_email: Optional[EmailStr] = Field(default=None, description="Remetente. Se não enviado, usa DEFAULT_FROM.")
    to: List[EmailStr] = Field(..., min_length=1, description="Lista de destinatários.")
    subject: str = Field(..., min_length=1, max_length=255)
    html: str = Field(..., min_length=1, description="Corpo do e-mail em HTML.")
    attachments: Optional[List[AttachmentIn]] = Field(default=None)
