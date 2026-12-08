from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    JWT_SECRET_KEY:str
    model_config = {"env_file":".env"}
settings = Settings()