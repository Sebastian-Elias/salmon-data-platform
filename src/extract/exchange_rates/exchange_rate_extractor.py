import datetime

import pandas as pd
import requests

from src.extract.base.base_extractor import BaseExtractor
from src.utils.logger import get_logger


class ExchangeRateExtractor(BaseExtractor):
    """
    Extractor del tipo de cambio USD/CLP desde mindicador.cl.
    Obtiene el historico completo desde 2000 hasta el año actual,
    consultando un endpoint por año.
    """

    BASE_URL = "https://mindicador.cl/api/dolar"

    def __init__(self):
        self.logger = get_logger(__name__)

    def extract(self) -> pd.DataFrame:
        self.logger.info("Extrayendo historico USD/CLP desde mindicador.cl...")

        current_year = datetime.date.today().year
        years = range(2000, current_year + 1)
        frames = []

        for year in years:
            self.logger.info(f"  Descargando año {year}...")
            response = requests.get(f"{self.BASE_URL}/{year}")
            response.raise_for_status()
            series = response.json()["serie"]
            frames.append(pd.DataFrame(series))

        df = pd.concat(frames, ignore_index=True)
        self.logger.info(f"Se obtuvieron {len(df)} registros en total.")
        return df
