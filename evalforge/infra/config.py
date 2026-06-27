from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

_VALID_ENVS = {"development", "staging", "production"}


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    ANTHROPIC_API_KEY: str
    OPENAI_API_KEY: str | None = None
    APP_ENV: str
    EVALUATOR_MODEL: str = "claude-sonnet-4-6"
    LOG_LEVEL: str = "INFO"
    LANGSMITH_API_KEY: str | None = None
    LANGSMITH_PROJECT: str = "evalforge"
    LANGCHAIN_TRACING_V2: str = "false"
    DATABASE_URL: str
    DATABASE_READER_URL: str
    REDIS_URL: str
    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRATION_MINUTES: int = 60

    EVALFORGE_INTERNAL_KEY: str | None = None

    STRIPE_SECRET_KEY: str | None = None
    STRIPE_WEBHOOK_SECRET: str | None = None
    STRIPE_PRO_PRICE_ID: str | None = None
    ALLOWED_ORIGINS: str = ""

    @field_validator("STRIPE_SECRET_KEY", "STRIPE_WEBHOOK_SECRET", "STRIPE_PRO_PRICE_ID")
    @classmethod
    def stripe_key_non_empty_if_set(cls, v: str | None) -> str | None:
        if v is not None and not v.strip():
            raise ValueError("Stripe config fields must not be empty when provided")
        return v

    @field_validator(
        "ANTHROPIC_API_KEY",
        "DATABASE_URL",
        "DATABASE_READER_URL",
        "REDIS_URL",
        "JWT_SECRET_KEY",
    )
    @classmethod
    def must_be_non_empty(cls, v: str, info) -> str:
        if not v.strip():
            raise ValueError(f"{info.field_name} must not be empty")
        return v

    @field_validator("APP_ENV")
    @classmethod
    def must_be_valid_env(cls, v: str) -> str:
        if v not in _VALID_ENVS:
            raise ValueError(
                f"APP_ENV must be one of {sorted(_VALID_ENVS)}, got '{v}'"
            )
        return v


settings = Settings()
