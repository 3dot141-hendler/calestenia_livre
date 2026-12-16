"""Configurações centralizadas da aplicação via variáveis de ambiente (.env)."""

from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):
    """Parâmetros de ambiente da API e diretórios estáticos."""

    app_name: str = "Calistenia Livre"
    app_version: str = "1.0.0"
    app_env: str = "development"
    debug: bool = True

    host: str = "0.0.0.0"
    port: int = 8000

    database_path: str = "data/calistenia_livre.db"
    cors_origins: str = "http://localhost:8000,http://127.0.0.1:8000"

    model_config = SettingsConfigDict(
        env_file=str(PROJECT_ROOT / ".env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @property
    def resolved_db_path(self) -> Path:
        """Retorna o caminho absoluto do arquivo SQLite."""
        db_path = Path(self.database_path)
        if db_path.is_absolute():
            return db_path
        return PROJECT_ROOT / db_path

    @property
    def frontend_dir(self) -> Path:
        """Retorna o diretório raiz do frontend estático."""
        return PROJECT_ROOT / "frontend"

    @property
    def cors_origin_list(self) -> list[str]:
        """Converte a string de origens CORS em lista limpa."""
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]


settings = Settings()
