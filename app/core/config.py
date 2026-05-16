from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "Tasks Management API"
    debug: bool = True

    database_url: str

    secret_key: str
    access_token_expire_minutes: int = 30

    class Config:
        env_file = ".env"
