from sqlalchemy import text

from src.utils.logger import get_logger


class UsdNokLoader:
    """
    Loader del tipo de cambio USD/NOK hacia PostgreSQL.
    """

    def __init__(self, engine):
        self.engine = engine
        self.logger = get_logger(__name__)
        self.insert_query = text("""
            INSERT INTO usd_nok_rates (fecha, valor_usd_nok)
            VALUES (:fecha, :valor_usd_nok)
            ON CONFLICT (fecha) DO NOTHING
        """)

    def load(self, df):
        self.logger.info(f"Iniciando carga de USD/NOK. Registros: {len(df)}")
        rows = df.to_dict(orient="records")
        with self.engine.begin() as conn:
            conn.execute(self.insert_query, rows)
        self.logger.info("Carga completada exitosamente en PostgreSQL.")
