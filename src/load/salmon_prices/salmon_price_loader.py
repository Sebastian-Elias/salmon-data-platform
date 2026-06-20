from sqlalchemy import text

from src.utils.logger import get_logger


class SalmonPriceLoader:
    """
    Loader de precios del salmón hacia PostgreSQL.
    """

    def __init__(self, engine):
        self.engine = engine
        self.logger = get_logger(__name__)

        self.insert_query = text("""
            INSERT INTO salmon_prices (week_start, price_nok)
            VALUES (:week_start, :price_nok)
            ON CONFLICT (week_start) DO NOTHING
        """)

    def load(self, df):
        """
        Carga el DataFrame en PostgreSQL.
        """

        self.logger.info("Iniciando carga de salmon prices en PostgreSQL...")

        records = df.to_dict(orient="records")

        with self.engine.begin() as conn:
            conn.execute(self.insert_query, records)

        self.logger.info(f"Carga completada: {len(records)} registros procesados")