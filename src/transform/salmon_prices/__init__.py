import pandas as pd

from src.utils.logger import get_logger


class SalmonPriceTransformer:
    """
    Transformer de precios del salmón.
    Convierte datos crudos de SSB en una serie temporal limpia.
    """

    def __init__(self):
        self.logger = get_logger(__name__)

    def transform(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Transforma el DataFrame de precios del salmón.
        """

        self.logger.info("Iniciando transformación de precios del salmón...")

        initial_count = len(df)

        # 1. Eliminar valores nulos
        df = df.dropna(subset=["price_nok"])

        # 2. Convertir week a fecha (lunes de cada semana)
        df["week_start"] = pd.to_datetime(
            df["week"] + "-1",
            format="%YU%W-%w"
        )

        # 3. Eliminar columna original week
        df = df.drop(columns=["week"])

        # 4. Asegurar tipo numérico estricto
        df["price_nok"] = pd.to_numeric(df["price_nok"], errors="raise")

        # 5. Ordenar por fecha
        df = df.sort_values("week_start")

        final_count = len(df)

        self.logger.info(
            f"Transformación completada: {initial_count} → {final_count} registros"
        )

        return df