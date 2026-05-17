from typing import Optional
from pydantic import computed_field
from pydantic_core import MultiHostUrl
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    db_host: Optional[str] = None
    db_port: Optional[int] = None
    db_user: Optional[str] = None
    db_password: Optional[str] = None
    db_name: Optional[str] = None

    @computed_field
    @property
    def database_url(self) -> str:
        return str(
                MultiHostUrl.build(
                    scheme="postgresql+asyncpg",
                    username=self.db_user,
                    password=self.db_password,
                    host=self.db_host,
                    port=self.db_port,
                    path=self.db_name
                    )
                )

    model_config = SettingsConfigDict(
            env_file=".env"
            )

settings = Settings()
