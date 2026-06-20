import requests

from src.extract.base.base_extractor import BaseExtractor


class PostApiExtractor(BaseExtractor):
    """
    Clase base para extractores que obtienen información desde APIs
    mediante solicitudes HTTP POST.
    """

    def __init__(self, url: str, payload: dict):
        """
        Inicializa el extractor con la URL de la API y el payload
        que será enviado en el cuerpo de la petición.
        """
        self.url = url
        self.payload = payload

    def extract(self):
        """
        Realiza una solicitud HTTP POST y devuelve la respuesta en formato JSON.
        """

        # Se realiza una petición a la API
        response = requests.post(self.url, json=self.payload)

        # Si la respuesta contiene un error HTTP, se lanzará una excepción
        response.raise_for_status()

        # Se devuelve el contenido convertido a JSON
        return response.json()