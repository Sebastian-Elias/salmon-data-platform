import datetime

import pandas as pd

from src.extract.base.api_extractor import ApiExtractor
from src.utils.logger import get_logger


class UsdNokExtractor(ApiExtractor):
    """
    Extractor del tipo de cambio USD/NOK desde Frankfurter API.
    Obtiene el historico completo desde 2000 hasta hoy.
    """

    def __init__(self):
        start = "2000-01-01"
        end = datetime.date.today().isoformat()
        url = f"https://api.frankfurter.dev/v1/{start}..{end}?from=USD&to=NOK"
        super().__init__(url)
        self.logger = get_logger(__name__)

    def extract(self) -> pd.DataFrame:
        self.logger.info("Extrayendo USD/NOK desde Frankfurter API...")

        response = super().extract()

        # response["rates"] = {"2000-01-03": {"NOK": 7.9901}, ...}
        rates = response["rates"]

        df = pd.DataFrame([
            {"fecha": date_str, "valor_usd_nok": values["NOK"]}
            for date_str, values in rates.items()
        ])

        self.logger.info(f"Se extrajeron {len(df)} registros de USD/NOK.")
        return df
