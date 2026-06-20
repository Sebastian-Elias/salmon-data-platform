import pandas as pd

from src.utils.logger import get_logger


class UsdNokTransformer:
    """
    Transformer para el tipo de cambio USD/NOK.
    """

    def __init__(self):
        self.logger = get_logger(__name__)

    def transform(self, df: pd.DataFrame) -> pd.DataFrame:
        self.logger.info("Transformando datos USD/NOK...")

        df["fecha"] = pd.to_datetime(df["fecha"]).dt.date
        df["valor_usd_nok"] = pd.to_numeric(df["valor_usd_nok"], errors="raise")
        df = df.sort_values("fecha", ignore_index=True)

        self.logger.info(f"Transformacion completada. {len(df)} registros.")
        return df
