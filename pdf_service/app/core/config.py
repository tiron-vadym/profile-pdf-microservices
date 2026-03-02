from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    JWT_SECRET: str
    JWT_ALGORITHM: str = "HS256"
    AWS_ACCESS_KEY_ID: str = "test"
    AWS_SECRET_ACCESS_KEY: str = "test"
    AWS_REGION: str = "us-east-1"
    SQS_QUEUE_NAME: str = "pdf-queue"
    S3_BUCKET: str = "pdf-bucket"

    class Config:
        env_file = ".env"


settings = Settings()
