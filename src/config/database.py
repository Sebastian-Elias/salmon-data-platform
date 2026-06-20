from sqlalchemy import create_engine

from src.config.settings import settings


def get_engine():
    """
    Crea y retorna el engine de SQLAlchemy.

    El engine NO abre conexión inmediatamente.
    Solo configura cómo conectarse a PostgreSQL.
    """

    # -----------------------------------------------------------------
    # Se construye la URL de conexión a partir de los campos
    # individuales definidos en Settings.
    #
    # Ejemplo:
    # postgresql+psycopg://usuario:password@localhost:5432/salmon_db
    # -----------------------------------------------------------------
    db = settings.database

    database_url = (
        f"postgresql+psycopg://{db.user}:{db.password}"
        f"@{db.host}:{db.port}/{db.name}?sslmode={db.sslmode}"
    )

    # -----------------------------------------------------------------
    # Se crea el engine de SQLAlchemy 2.0
    # -----------------------------------------------------------------
    return create_engine(database_url)