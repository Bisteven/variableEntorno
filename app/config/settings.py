"""
settings.py - Módulo de configuración
Carga las variables de entorno desde el archivo .env usando python-dotenv.
"""

import os
from dotenv import load_dotenv

# Cargar las variables del archivo .env
load_dotenv()


def get_config() -> dict:
    """
    Retorna un diccionario con la configuración cargada desde las variables de entorno.

    Returns:
        dict: Configuración de la aplicación.
    """
    return {
        "app_name": os.getenv("APP_NAME", "Sistema Usuarios"),
        "app_version": os.getenv("APP_VERSION", "1.0"),
        "admin_user": os.getenv("ADMIN_USER", "admin"),
    }


def mostrar_bienvenida() -> None:
    """Imprime un mensaje de bienvenida usando los datos de configuración."""
    config = get_config()
    print("=" * 50)
    print(f"  {config['app_name']} v{config['app_version']}")
    print(f"  Usuario administrador: {config['admin_user']}")
    print("=" * 50)
