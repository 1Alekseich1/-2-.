from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    database_url: str
    sql_echo: bool = False
    prefix: str = "/api/v1"


settings = Settings()
