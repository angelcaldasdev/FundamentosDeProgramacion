from etapa1_unidimensional import ejecutar_etapa_1
from etapa2_matriz import ejecutar_etapa_2
from etapa3_operaciones import ejecutar_etapa_3
from etapa4_ordenamiento import ejecutar_etapa_4


def mostrar_menu_general() -> None:
    """Imprime el menú principal del Laboratorio 03."""
    print("\n==============================================")
    print(" LABORATORIO 03 - LISTAS, MATRICES Y ORDENAMIENTO")
    print("==============================================")
    print("1. Etapa 1: Lista unidimensional (10 enteros)")
    print("2. Etapa 2: Matriz bidimensional (3x3)")
    print("3. Etapa 3: Operaciones sobre lista dinámica")
    print("4. Etapa 4: Ordenamiento Burbuja y Selección")
    print("5. Salir")


def ejecutar_laboratorio_3() -> None:
    """Coordina la ejecución modular de todas las etapas del laboratorio."""
    continuar = True

    while continuar:
        mostrar_menu_general()
        opcion = input("Seleccione la etapa que desea ejecutar: ").strip()

        if opcion == "1":
            ejecutar_etapa_1()
        elif opcion == "2":
            ejecutar_etapa_2()
        elif opcion == "3":
            ejecutar_etapa_3()
        elif opcion == "4":
            ejecutar_etapa_4()
        elif opcion == "5":
            print("Cerrando Laboratorio 03. ¡Buen trabajo!")
            continuar = False
        else:
            print("Opción inválida. Seleccione un número del 1 al 5.")


if __name__ == "__main__":
    ejecutar_laboratorio_3()