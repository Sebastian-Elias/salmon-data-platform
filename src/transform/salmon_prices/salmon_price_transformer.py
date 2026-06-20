import pandas as pd

from src.utils.logger import get_logger


class SalmonPriceTransformer:
    """
    Transformer para precios del salmón (SSB).
    """

    def __init__(self):
        self.logger = get_logger(__name__)

    def transform(self, df: pd.DataFrame) -> pd.DataFrame:
        self.logger.info("Iniciando transformación de salmon prices...")

        initial_count = len(df)

        # 1. Eliminar nulos
        df = df.dropna(subset=["price_nok"]).copy()

        # 2. Convertir week ISO (SSB format: 2026U24 → 2026-W24-1)
        df["week_start"] = pd.to_datetime(
            df["week"].str.replace("U", "-W") + "-1",
            format="%G-W%V-%u"
        )

        # 3. Limpiar columna original
        df = df.drop(columns=["week"])

        # 4. Asegurar tipo numérico
        df["price_nok"] = pd.to_numeric(df["price_nok"], errors="raise")

        # 5. Orden + reset index (mejora menor pero buena práctica)
        df = df.sort_values("week_start", ignore_index=True)

        final_count = len(df)

        self.logger.info(
            f"Transformación completada: {initial_count} → {final_count} registros"
        )

        return df