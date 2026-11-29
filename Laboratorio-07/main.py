from comparacion import ejecutar_comparacion
from entregas import (
    buscar_entrega_recursivo,
    contar_archivos_palabra_recursivo,
    mostrar_entregas,
    obtener_entregas_simuladas,
    sumar_puntajes_recursivo,
)


def mostrar_menu_lab7() -> None:
    """Imprime el menú principal del Laboratorio 07."""
    print("\n============================================================")
    print(" LABORATORIO 07 - RECURSIVIDAD Y ANÁLISIS DE ENTREGAS")
    print("============================================================")
    print("1. Listar entregas digitales simuladas")
    print("2. Calcular sumatoria recursiva de puntajes")
    print("3. Buscar entrega por código de estudiante (recursivo)")
    print("4. Contar archivos por palabra clave (recursivo, ej. 'final' o 'v2')")
    print("5. Comparar soluciones recursivas vs. iterativas")
    print("6. Salir")


def ejecutar_laboratorio_7() -> None:
    """Coordina las operaciones recursivas e iterativas sobre las entregas."""
    entregas = obtener_entregas_simuladas()
    continuar = True

    while continuar:
        mostrar_menu_lab7()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            mostrar_entregas(entregas)

        elif opcion == "2":
            total = sumar_puntajes_recursivo(entregas)
            print(f"\nSumatoria recursiva de puntajes ({len(entregas)} entregas): {total}")

        elif opcion == "3":
            codigo = input("Ingrese el código de estudiante a buscar: ").strip()
            if not codigo:
                print("Error: el código de búsqueda no puede estar vacío.")
            else:
                encontrada = buscar_entrega_recursivo(entregas, codigo)
                if encontrada:
                    print(
                        f"Entrega encontrada -> Código: {encontrada['codigo']} | "
                        f"Archivo: {encontrada['archivo']} | Puntaje: {encontrada['puntaje']} | "
                        f"Obs: {encontrada['observaciones']}"
                    )
                else:
                    print(f"No se encontró ninguna entrega con el código '{codigo}'.")

        elif opcion == "4":
            palabra = input("Ingrese la palabra clave a contar (ej. 'final' o 'v2'): ").strip()
            if not palabra:
                print("Error: la palabra clave no puede estar vacía.")
            else:
                cantidad = contar_archivos_palabra_recursivo(entregas, palabra)
                print(f"Archivos que contienen '{palabra}': {cantidad}")

        elif opcion == "5":
            ejecutar_comparacion(entregas)

        elif opcion == "6":
            print("Cerrando Laboratorio 07. ¡Éxitos con la ejecución!")
            continuar = False

        else:
            print("Opción inválida. Seleccione un número del 1 al 6.")


if __name__ == "__main__":
    ejecutar_laboratorio_7()