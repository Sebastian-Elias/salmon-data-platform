import requests

from src.extract.base.base_extractor import BaseExtractor


class ApiExtractor(BaseExtractor):
    """
    Clase base para extractores que obtienen información desde APIs.
    """

    def __init__(self, url: str):
        """
        Inicializa el extractor con la URL de la API.
        """
        self.url = url

    def extract(self):
        """
        Realiza una solicitud HTTP GET y devuelve la respuesta en formato JSON.
        """

        # Se realiza una petición a la API
        response = requests.get(self.url)

        # Si la respuesta contiene un error HTTP, se lanzará una excepción
        response.raise_for_status()

        # Se devuelve el contenido convertido a JSON
        return response.json()