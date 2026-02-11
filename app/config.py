from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    smtp_host: str = Field(default="smtp.hostinger.com", alias="SMTP_HOST")
    smtp_port: int = Field(default=587, alias="SMTP_PORT")
    smtp_username: str = Field(alias="SMTP_USERNAME")
    smtp_password: str = Field(alias="SMTP_PASSWORD")

    smtp_use_ssl: bool = Field(default=False, alias="SMTP_USE_SSL")
    smtp_use_starttls: bool = Field(default=True, alias="SMTP_USE_STARTTLS")
    smtp_timeout_seconds: int = Field(default=20, alias="SMTP_TIMEOUT_SECONDS")

    default_from: str | None = Field(default=None, alias="DEFAULT_FROM")
    default_from_name: str | None = Field(default=None, alias="DEFAULT_FROM_NAME")  # <-- add

    api_key: str | None = Field(default=None, alias="API_KEY")

settings = Settings()
