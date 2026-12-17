from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    secret_key: str = Field(min_length=32)
    origins: list[str]
    database_url: str
    sql_echo: bool = False
    prefix: str = "/api/v1"


settings = Settings()
