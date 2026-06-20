import pandas as pd

from src.utils.logger import get_logger


class ExchangeRateTransformer:
    """
    Transformer encargado de limpiar y preparar los datos
    del tipo de cambio USD/CLP.
    """

    def __init__(self):
        """
        Inicializa el logger del módulo.
        """

        # Se crea el logger para registrar eventos durante la transformación
        self.logger = get_logger(__name__)

    def transform(self, df):
        """
        Recibe un DataFrame crudo y devuelve un DataFrame transformado.

        Parámetros
        ----------
        df : pandas.DataFrame
            DataFrame obtenido desde ExchangeRateExtractor.

        Retorna
        -------
        pandas.DataFrame
            DataFrame limpio y listo para ser almacenado en la base de datos.
        """

        self.logger.info("Transformando datos del tipo de cambio USD/CLP.")

        # ---------------------------------------------------------------------
        # Paso 1: convertir la columna fecha desde string ISO a datetime
        #
        # Ejemplo:
        # "2026-06-18T04:00:00.000Z"
        # ↓
        # 2026-06-18 04:00:00+00:00
        # ---------------------------------------------------------------------
        df["fecha"] = pd.to_datetime(df["fecha"])

        # ---------------------------------------------------------------------
        # Paso 2: conservar únicamente la fecha y descartar la hora
        #
        # Ejemplo:
        # 2026-06-18 04:00:00+00:00
        # ↓
        # 2026-06-18
        # ---------------------------------------------------------------------
        df["fecha"] = df["fecha"].dt.date

        # ---------------------------------------------------------------------
        # Paso 3: renombrar la columna "valor" por un nombre más descriptivo
        # y compatible con SQL
        #
        # valor
        # ↓
        # valor_usd_clp
        # ---------------------------------------------------------------------
        df = df.rename(
            columns={
                "valor": "valor_usd_clp"
            }
        )

        # ---------------------------------------------------------------------
        # Paso 4: asegurar que la columna del tipo de cambio sea numérica
        #
        # Si algún valor no puede convertirse a número,
        # pandas lanzará una excepción.
        # ---------------------------------------------------------------------
        df["valor_usd_clp"] = pd.to_numeric(
            df["valor_usd_clp"],
            errors="raise"
        )

        # ---------------------------------------------------------------------
        # Paso 5: ordenar los registros por fecha
        #
        # De esta forma los datos quedan organizados cronológicamente.
        # ---------------------------------------------------------------------
        df = df.sort_values(
            by="fecha",
            ignore_index=True
        )

        # Se registra la finalización del proceso de transformación
        self.logger.info(
            f"Transformación completada. Se transformaron {len(df)} registros."
        )

        # Se devuelve el DataFrame limpio y listo para la capa Load
        return df