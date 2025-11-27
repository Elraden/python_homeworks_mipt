import tomllib
from pathlib import Path


class Settings:
    def __init__(self, path: str = "settings.toml"):
        config_path = Path(path)

        with config_path.open("rb") as f:
            data = tomllib.load(f)

        db = data["db_settings"]
        redis = data["redis"]

        self.db_name: str = db["db_name"]
        self.db_user: str = db["db_user"]
        self.db_password: str = db["db_password"]
        self.db_host: str = db["db_host"]
        self.db_port: int = db["db_port"]

        self.redis_host: str = redis["host"]
        self.redis_port: str = redis["port"]
        self.redis_db: str = redis["db"]

    @property
    def database_url(self) -> str:
        return (
            f"postgresql+asyncpg://"
            f"{self.db_user}:{self.db_password}"
            f"@{self.db_host}:{self.db_port}/{self.db_name}"
        )

    @property
    def sync_database_url(self) -> str:
        return (
            f"postgresql://"
            f"{self.db_user}:{self.db_password}"
            f"@{self.db_host}:{self.db_port}/{self.db_name}"
        )

settings = Settings()
