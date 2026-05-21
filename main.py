"""
main.py - Punto de entrada del Sistema Modular de Gestión de Usuarios.
Ejecuta el menú principal de la aplicación en consola.
"""

from app.config.settings import mostrar_bienvenida
from app.usuarios.gestor import GestorUsuarios
from app.usuarios.validaciones import ErrorValidacion


def mostrar_menu() -> None:
    """Imprime el menú principal."""
    print("\n--- MENÚ PRINCIPAL ---")
    print("1. Registrar usuario")
    print("2. Listar usuarios")
    print("3. Buscar usuario por nombre")
    print("4. Buscar usuario por ID")
    print("5. Salir")
    print("----------------------")


def registrar(gestor: GestorUsuarios) -> None:
    """Solicita datos al usuario y lo registra."""
    print("\n[Registrar nuevo usuario]")
    nombre = input("Nombre completo : ")
    edad = input("Edad            : ")
    email = input("Correo          : ")
    try:
        usuario = gestor.registrar_usuario(nombre, edad, email)
        print(f"\n✅ Usuario registrado exitosamente: {usuario}")
    except ErrorValidacion as e:
        print(f"\n⚠️  Error de validación: {e}")


def listar(gestor: GestorUsuarios) -> None:
    """Muestra la lista de usuarios registrados."""
    usuarios = gestor.listar_usuarios()
    print(f"\n[Usuarios registrados: {len(usuarios)}]")
    if not usuarios:
        print("  No hay usuarios registrados aún.")
        return
    print(f"{'ID':<5} {'Nombre':<25} {'Edad':<6} {'Email'}")
    print("-" * 60)
    for u in usuarios:
        print(f"{u['id']:<5} {u['nombre']:<25} {u['edad']:<6} {u['email']}")


def buscar_nombre(gestor: GestorUsuarios) -> None:
    """Busca usuarios por nombre."""
    termino = input("\nIngrese nombre o parte del nombre: ")
    resultados = gestor.buscar_por_nombre(termino)
    if resultados:
        print(f"\nSe encontraron {len(resultados)} resultado(s):")
        for u in resultados:
            print(f"  [{u['id']}] {u['nombre']} | {u['edad']} años | {u['email']}")
    else:
        print("  No se encontraron usuarios con ese término.")


def buscar_id(gestor: GestorUsuarios) -> None:
    """Busca un usuario por su ID."""
    try:
        id_input = int(input("\nIngrese el ID del usuario: "))
        usuario = gestor.buscar_por_id(id_input)
        if usuario:
            print(f"\nUsuario encontrado: {usuario}")
        else:
            print(f"  No existe un usuario con ID {id_input}.")
    except ValueError:
        print("  El ID debe ser un número entero.")


def main() -> None:
    """Función principal que ejecuta el ciclo del menú."""
    mostrar_bienvenida()
    gestor = GestorUsuarios()

    opciones = {
        "1": registrar,
        "2": listar,
        "3": buscar_nombre,
        "4": buscar_id,
    }

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "5":
            print("\n👋 Hasta luego. ¡Hasta la próxima!")
            break
        elif opcion in opciones:
            opciones[opcion](gestor)
        else:
            print("  Opción no válida. Por favor ingrese un número del 1 al 5.")


if __name__ == "__main__":
    main()
