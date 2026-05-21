"""
validaciones.py - Módulo de validaciones de datos de usuario.
Contiene funciones para validar nombre, edad y otros campos de entrada.
"""


class ErrorValidacion(Exception):
    """Excepción personalizada para errores de validación."""
    pass


def validar_nombre(nombre: str) -> str:
    """
    Valida que el nombre no esté vacío y solo contenga letras y espacios.

    Args:
        nombre: Nombre del usuario a validar.

    Returns:
        El nombre limpio (strip) si es válido.

    Raises:
        ErrorValidacion: Si el nombre es inválido.
    """
    nombre = nombre.strip()
    if not nombre:
        raise ErrorValidacion("El nombre no puede estar vacío.")
    if not all(c.isalpha() or c.isspace() for c in nombre):
        raise ErrorValidacion("El nombre solo puede contener letras y espacios.")
    return nombre


def validar_edad(edad_str: str) -> int:
    """
    Valida que la edad sea un número entero positivo y razonable.

    Args:
        edad_str: Cadena de texto con la edad ingresada.

    Returns:
        La edad como entero si es válida.

    Raises:
        ErrorValidacion: Si la edad no es válida.
    """
    try:
        edad = int(edad_str)
    except ValueError:
        raise ErrorValidacion("La edad debe ser un número entero.")

    if edad < 0:
        raise ErrorValidacion("La edad no puede ser negativa.")
    if edad > 120:
        raise ErrorValidacion("La edad ingresada no es realista (máximo 120 años).")
    return edad


def validar_email(email: str) -> str:
    """
    Realiza una validación básica del formato de correo electrónico.

    Args:
        email: Dirección de correo a validar.

    Returns:
        El email limpio si es válido.

    Raises:
        ErrorValidacion: Si el formato del email es inválido.
    """
    email = email.strip()
    if "@" not in email or "." not in email.split("@")[-1]:
        raise ErrorValidacion("El correo electrónico no tiene un formato válido.")
    return email
