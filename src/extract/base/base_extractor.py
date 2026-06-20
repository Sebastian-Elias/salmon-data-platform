from abc import ABC, abstractmethod


class BaseExtractor(ABC):
    """
    Clase base abstracta para todos los extractores.
    """

    @abstractmethod
    def extract(self):
        """
        Método que deberá implementar cualquier extractor.

        La responsabilidad de este método será obtener los datos
        desde una fuente externa (API, CSV, Excel, etc.).

        Cada clase hija definirá cómo realizar dicha extracción.
        """

        # No se implementa lógica aquí.
        # La implementación concreta queda delegada a las clases hijas.
        pass