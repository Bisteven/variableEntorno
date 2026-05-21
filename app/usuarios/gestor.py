"""
gestor.py - Módulo de gestión de usuarios.
Contiene la clase GestorUsuarios con métodos para registrar,
listar y buscar usuarios en memoria.
"""

from app.usuarios.validaciones import validar_nombre, validar_edad, validar_email, ErrorValidacion


class GestorUsuarios:
    """Clase que gestiona el registro y consulta de usuarios."""

    def __init__(self):
        """Inicializa el gestor con una lista vacía de usuarios."""
        self._usuarios: list[dict] = []

    def registrar_usuario(self, nombre: str, edad: str, email: str) -> dict:
        """
        Registra un nuevo usuario tras validar sus datos.

        Args:
            nombre: Nombre del usuario.
            edad: Edad del usuario (cadena de texto).
            email: Correo electrónico del usuario.

        Returns:
            El diccionario del usuario registrado.

        Raises:
            ErrorValidacion: Si algún dato no es válido.
        """
        nombre_valido = validar_nombre(nombre)
        edad_valida = validar_edad(edad)
        email_valido = validar_email(email)

        # Verificar que el email no esté ya registrado
        if any(u["email"] == email_valido for u in self._usuarios):
            raise ErrorValidacion(f"El correo '{email_valido}' ya está registrado.")

        usuario = {
            "id": len(self._usuarios) + 1,
            "nombre": nombre_valido,
            "edad": edad_valida,
            "email": email_valido,
        }
        self._usuarios.append(usuario)
        return usuario

    def listar_usuarios(self) -> list[dict]:
        """
        Retorna la lista de todos los usuarios registrados.

        Returns:
            Lista de diccionarios con datos de usuarios.
        """
        return list(self._usuarios)

    def buscar_por_nombre(self, termino: str) -> list[dict]:
        """
        Busca usuarios cuyo nombre contenga el término dado (sin distinción de mayúsculas).

        Args:
            termino: Cadena de búsqueda.

        Returns:
            Lista de usuarios que coinciden con el término.
        """
        termino = termino.strip().lower()
        return [u for u in self._usuarios if termino in u["nombre"].lower()]

    def buscar_por_id(self, id_usuario: int) -> dict | None:
        """
        Busca un usuario por su ID.

        Args:
            id_usuario: Identificador numérico del usuario.

        Returns:
            El diccionario del usuario si existe, None si no se encuentra.
        """
        for u in self._usuarios:
            if u["id"] == id_usuario:
                return u
        return None

    def total_usuarios(self) -> int:
        """Retorna el número total de usuarios registrados."""
        return len(self._usuarios)
