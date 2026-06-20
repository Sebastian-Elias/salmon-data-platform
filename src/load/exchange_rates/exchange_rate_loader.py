from sqlalchemy import text

from src.utils.logger import get_logger


class ExchangeRateLoader:
    """
    Loader encargado de insertar datos del tipo de cambio USD/CLP
    en la base de datos PostgreSQL.
    """

    def __init__(self, engine):
        self.engine = engine
        self.logger = get_logger(__name__)

        self.insert_query = text("""
            INSERT INTO exchange_rates (fecha, valor_usd_clp)
            VALUES (:fecha, :valor_usd_clp)
            ON CONFLICT (fecha) DO NOTHING
        """)

    def load(self, df):
        """
        Inserta los datos en PostgreSQL.
        """

        self.logger.info(f"Iniciando carga de datos. Registros a insertar: {len(df)}")

        rows = df.to_dict(orient="records")

        with self.engine.begin() as conn:
            conn.execute(self.insert_query, rows)

        self.logger.info("Carga completada exitosamente en PostgreSQL.")