import pandas as pd

from src.extract.base.post_api_extractor import PostApiExtractor
from src.utils.logger import get_logger


class SalmonPriceExtractor(PostApiExtractor):
    """
    Extractor de precios del salmón desde Statistics Norway (SSB).
    """

    def __init__(self):
        """
        Inicializa la URL y el payload necesarios para consultar
        el precio por kilo del salmón fresco.
        """

        url = "https://data.ssb.no/api/v0/en/table/03024"

        payload = {
            "query": [
                {
                    "code": "VareGrupper2",
                    "selection": {
                        "filter": "item",
                        "values": ["01"]
                    }
                },
                {
                    "code": "ContentsCode",
                    "selection": {
                        "filter": "item",
                        "values": ["Kilopris"]
                    }
                },
                {
                    "code": "Tid",
                    "selection": {
                        "filter": "all",
                        "values": ["*"]
                    }
                }
            ],
            "response": {
                "format": "json-stat2"
            }
        }

        super().__init__(url, payload)

        # Se inicializa el logger
        self.logger = get_logger(__name__)

    def extract(self) -> pd.DataFrame:
        """
        Extrae el histórico completo de precios del salmón y
        devuelve un DataFrame con las columnas week y price_nok.
        """

        # Se informa el inicio de la extracción
        self.logger.info("Extrayendo precios del salmón desde Statistics Norway (SSB)...")

        # Se obtiene la respuesta JSON desde la API
        response = super().extract()

        # Se obtienen las semanas
        weeks = list(
            response["dimension"]["Tid"]["category"]["label"].keys()
        )

        # Se obtienen los precios
        prices = response["value"]

        # Se construye el DataFrame
        df = pd.DataFrame(
            {
                "week": weeks,
                "price_nok": prices
            }
        )

        # Se informa cuántos registros fueron obtenidos
        self.logger.info(f"Se extrajeron {len(df)} registros de precios del salmón.")

        return df