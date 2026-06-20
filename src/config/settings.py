# Importamos el decorador dataclass, que nos permite definir clases
# principalmente destinadas a almacenar datos sin escribir manualmente
# métodos como __init__() o __repr__().
from dataclasses import dataclass

# El módulo os nos permite interactuar con el sistema operativo.
# En este caso, lo utilizaremos para leer variables de entorno.
import os

# load_dotenv() es una función proporcionada por python-dotenv
# que carga automáticamente las variables definidas en el archivo .env
# y las hace disponibles mediante os.getenv().
from dotenv import load_dotenv


# Cargamos las variables del archivo .env una sola vez al importar el módulo.
# Después de esta llamada, podremos acceder a ellas mediante os.getenv().
load_dotenv()


# frozen=True hace que las instancias sean inmutables.
# Una vez creado el objeto, sus atributos no podrán modificarse.
# La configuración de una aplicación normalmente no debería cambiar
# durante la ejecución.
@dataclass(frozen=True)
class DatabaseSettings:
    # Host donde se encuentra PostgreSQL.
    host: str

    # Puerto utilizado por PostgreSQL.
    # Aunque llega como string desde .env, aquí ya trabajaremos con int.
    port: int

    # Nombre de la base de datos.
    name: str

    # Usuario utilizado para conectarse a PostgreSQL.
    user: str

    # Contraseña del usuario.
    password: str

    # Modo SSL para la conexión. "prefer" funciona en local,
    # "require" es obligatorio en proveedores cloud como Neon.
    sslmode: str = "prefer"


# Clase principal que agrupa toda la configuración de la aplicación.
# Si en el futuro agregamos AWS, APIs externas o logging,
# podremos añadir nuevas secciones aquí.
@dataclass(frozen=True)
class Settings:

    # Configuración relacionada con la base de datos.
    database: DatabaseSettings

    # Entorno de ejecución:
    # development, testing o production.
    env: str


# El guion bajo inicial (_) es una convención en Python que indica
# que esta función es de uso interno del módulo.
# No forma parte de la API pública.
def _require(key: str) -> str:
    """
    Obtiene una variable de entorno obligatoria.

    Args:
        key:
            Nombre de la variable de entorno.

    Returns:
        El valor asociado a esa variable.

    Raises:
        ValueError:
            Si la variable no existe o está vacía.
    """

    # Intentamos leer la variable desde el entorno.
    # os.getenv() devuelve None si no existe.
    value = os.getenv(key)

    # Si la variable no existe o contiene solamente espacios,
    # detenemos inmediatamente la aplicación.
    # Esto sigue el principio "fail fast".
    if value is None or value.strip() == "":
        raise ValueError(
            f"Required environment variable '{key}' is not defined."
        )

    # Si la variable es válida, devolvemos su valor.
    return value


# Esta función centraliza toda la lógica de construcción
# y validación de la configuración.
def load_settings() -> Settings:
    """
    Carga y valida la configuración de la aplicación.
    """

    # Construimos la configuración de la base de datos.
    # Todas estas variables son obligatorias.
    database = DatabaseSettings(

        # Dirección del servidor PostgreSQL.
        host=_require("DB_HOST"),

        # DB_PORT llega como string desde .env.
        # Aquí realizamos la conversión a int para que el resto
        # del sistema trabaje con el tipo correcto.
        port=int(_require("DB_PORT")),

        # Nombre de la base de datos.
        name=_require("DB_NAME"),

        # Usuario de PostgreSQL.
        user=_require("DB_USER"),

        # Contraseña del usuario.
        password=_require("DB_PASSWORD"),

        # DB_SSLMODE es opcional. Si no está en .env, usa "prefer".
        sslmode=os.getenv("DB_SSLMODE", "prefer"),
    )

    # ENV es opcional.
    # Si no existe en .env, asumimos development por defecto.
    env = os.getenv("ENV", "development")

    # Construimos y devolvemos el objeto Settings completo.
    return Settings(
        database=database,
        env=env,
    )


# Creamos una única instancia de configuración cuando el módulo se importa.
# Todos los demás módulos harán:
#
# from src.config.settings import settings
#
# y compartirán este mismo objeto.
#
# Esto evita volver a leer el archivo .env múltiples veces.
settings = load_settings()