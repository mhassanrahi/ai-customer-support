from dotenv import load_dotenv
from pydantic import Field
from pydantic_settings import BaseSettings

# Load .env into the environment, so Pydantic AI also finds OPENAI_API_KEY.
load_dotenv()


class Settings(BaseSettings):
    google_client_id: str
    google_client_secret: str
    google_refresh_token: str
    database_url: str
    classifier_model: str = Field(
        default="openai:gpt-6-luna",
        validation_alias="CLASSIFIER_MODEL",
    )
    agent_model: str = Field(
        default="openai:gpt-6.1-terra",
        validation_alias="AGENT_MODEL",
    )
    poll_interval_seconds: int = Field(
        default=60,
        validation_alias="POLL_INTERVAL_SECONDS",
    )
    dashboard_username: str = "admin"
    dashboard_password: str = ""


settings = Settings()