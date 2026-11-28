"""
main.py
Menú principal y navegación del sistema LabTech (Laboratorio 06).
Ejecutar con:  python main.py
"""
from equipos import (
    cargar_equipos_iniciales,
    registrar_equipo,
    listar_equipos_disponibles,
    mostrar_todos_los_equipos,
)
from prestamos import registrar_prestamo, devolver_equipo
from reportes import consultar_disponibilidad_por_categoria
from persistencia import cargar_datos, guardar_datos   # CAMBIO 1: nuevo import


def mostrar_menu():
    """Imprime el menú principal."""
    print("\n=========================================")
    print("       SISTEMA DE GESTIÓN LABTECH")
    print("          LABORATORIO 06")
    print("=========================================\n")
    print("1. Registrar equipo")
    print("2. Registrar préstamo")
    print("3. Devolver equipo")
    print("4. Listar equipos disponibles")
    print("5. Consultar disponibilidad por categoría")
    print("6. Mostrar todos los equipos")
    print("7. Salir\n")


def main():
    """Bucle principal: muestra el menú y llama a la función elegida."""
    # CAMBIO 2: primero se intenta recuperar el archivo JSON;
    # si no existe (primera ejecución), se carga el inventario de ejemplo.
    if not cargar_datos():
        cargar_equipos_iniciales()

    acciones = {
        "1": registrar_equipo,
        "2": registrar_prestamo,
        "3": devolver_equipo,
        "4": listar_equipos_disponibles,
        "5": consultar_disponibilidad_por_categoria,
        "6": mostrar_todos_los_equipos,
    }
    while True:
        mostrar_menu()
        try:
            opcion = input("Seleccione una opción: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nPrograma finalizado.")
            break
        if opcion == "7":
            print("Gracias por usar LabTech. ¡Hasta pronto!")
            break
        accion = acciones.get(opcion)
        if accion is None:
            print("  [ERROR] Opción no válida. Elija un número del 1 al 7.")
        else:
            accion()
            # CAMBIO 3: tras registrar, prestar o devolver se guarda en el JSON
            if opcion in ("1", "2", "3"):
                guardar_datos()


if __name__ == "__main__":
    main()