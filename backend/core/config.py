import os
from dotenv import load_dotenv

from pathlib import Path
env_path = Path('.') / '.env'
load_dotenv(dotenv_path=env_path)


class Settings:
    PROJECT_TITLE: str = "Blog"
    PROJECT_VERSION: str = "0.1.0"

    PROSTGRES_USER: str = os.getenv("PROSTGRES_USER")
    PROSTGRES_PASSWORD: str = os.getenv("PROSTGRES_PASSWORD")
    PROSTGRES_SERVER: str = os.getenv("PROSTGRES_SERVER", "localhost")
    PROSTGRES_PORT: int = os.getenv("PROSTGRES_PORT", 5432)
    PROSTGRES_DB: str = os.getenv("PROSTGRES_DB")
    DATABASE_URL: str = f"postgresql://{PROSTGRES_USER}:{PROSTGRES_PASSWORD}@{PROSTGRES_SERVER}:{PROSTGRES_PORT}/{PROSTGRES_DB}"


settings = Settings()
