from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str

    groq_api_key: str

    jwt_secret_key: str
    jwt_algorithm: str
    access_token_expire_minutes: int

    paystack_secret_key: str
    paystack_public_key: str

    class Config:
        env_file = ".env"


settings = Settings()