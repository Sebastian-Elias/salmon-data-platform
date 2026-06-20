import logging


def get_logger(name: str) -> logging.Logger:
    """
    Crea y devuelve una instancia de logger configurada.

    Parameters
    ----------
    name : str
        Nombre del módulo que solicita el logger.

    Returns
    -------
    logging.Logger
        Logger configurado para ser utilizado en el módulo.
    """

    # basicConfig configura el logger raíz.
    # En v0.1 solamente necesitamos mostrar mensajes en consola.
    logging.basicConfig(

        # INFO mostrará mensajes INFO, WARNING, ERROR y CRITICAL.
        level=logging.INFO,

        # Define el formato con el que aparecerán los mensajes.
        # asctime -> fecha y hora
        # name -> nombre del módulo que genera el mensaje
        # levelname -> nivel del mensaje
        # message -> contenido del mensaje
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )

    # Se devuelve un logger asociado al módulo que lo solicita.
    # Usualmente se utilizará:
    #
    # logger = get_logger(__name__)
    #
    # De esta manera será posible identificar desde qué parte
    # del proyecto proviene cada mensaje.
    return logging.getLogger(name)