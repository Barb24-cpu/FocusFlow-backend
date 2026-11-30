import os
from dotenv import load_dotenv
load_dotenv()

def _normalize_db_url(url: str) -> str:
    if url.startswith("postgres://"):
        return "postgresql://" + url[len("postgres://"):]
    return url


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "focusflow-secret-key-change-this")
    SQLALCHEMY_DATABASE_URI = _normalize_db_url(os.environ.get("DATABASE_URL", "sqlite:///focusflow.db"))
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = os.environ.get("JWT_SECRET_KEY", "focusflow-jwt-secret")
    FERNET_KEY = os.environ.get("FERNET_KEY")
    ACCESS_TOKEN_EXPIRE_MINUTES = int(os.environ.get("ACCESS_TOKEN_EXPIRE_MINUTES", "60"))
    JWT_ALGORITHM = os.environ.get("JWT_ALGORITHM", "HS256")

settings = Config
