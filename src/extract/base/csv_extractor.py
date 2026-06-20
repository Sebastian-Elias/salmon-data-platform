import pandas as pd

from src.extract.base.base_extractor import BaseExtractor


class CsvExtractor(BaseExtractor):
    """
    Clase base para extractores que leen archivos CSV.
    """

    def __init__(self, file_path: str):
        """
        Inicializa el extractor con la ruta del archivo CSV.
        """
        self.file_path = file_path

    def extract(self):
        """
        Lee el archivo CSV y devuelve un DataFrame.
        """

        # pandas se encarga de interpretar el archivo CSV
        df = pd.read_csv(self.file_path)

        # Se devuelve el DataFrame resultante
        return df