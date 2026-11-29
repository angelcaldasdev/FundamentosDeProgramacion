from cadenas import ejecutar_manipulacion_cadenas
from paralelas import ejecutar_listas_paralelas
from usuarios import ejecutar_estructura_combinada


def mostrar_menu_lab4() -> None:
    """Imprime el menú principal del Laboratorio 04."""
    print("\n========================================================")
    print(" LABORATORIO 04 - CADENAS, PARALELAS Y ORDENAMIENTO")
    print("========================================================")
    print("1. Manipulación de cadenas (subcadena, buscar, reemplazar, split)")
    print("2. Listas paralelas (nombres y edades)")
    print("3. Estructura combinada (búsqueda por ciudad y orden alfabético)")
    print("4. Ejecutar los 3 bloques en secuencia")
    print("5. Salir")


def ejecutar_laboratorio_4() -> None:
    """Coordina la ejecución modular de los bloques del Laboratorio 04."""
    continuar = True

    while continuar:
        mostrar_menu_lab4()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            ejecutar_manipulacion_cadenas()
        elif opcion == "2":
            ejecutar_listas_paralelas()
        elif opcion == "3":
            ejecutar_estructura_combinada()
        elif opcion == "4":
            ejecutar_manipulacion_cadenas()
            ejecutar_listas_paralelas()
            ejecutar_estructura_combinada()
        elif opcion == "5":
            print("Cerrando Laboratorio 04. ¡Éxitos con el run!")
            continuar = False
        else:
            print("Opción inválida. Seleccione un número del 1 al 5.")


if __name__ == "__main__":
    ejecutar_laboratorio_4()