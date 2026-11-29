def buscar_edad_por_nombre(nombres: list, edades: list, nombre_buscado: str) -> int:
    """Busca un nombre en la lista y retorna su edad alineada por índice, o -1 si no existe."""
    nombre_limpio = nombre_buscado.strip().lower()
    for indice in range(len(nombres)):
        if nombres[indice].strip().lower() == nombre_limpio:
            return edades[indice]
    return -1


def mostrar_listas_paralelas(nombres: list, edades: list) -> None:
    """Muestra los elementos alineados por índice de ambas listas paralelas."""
    print("\nRegistro actual (listas paralelas):")
    for indice in range(len(nombres)):
        print(f"  [{indice}] {nombres[indice]} -> {edades[indice]} años")


def ejecutar_listas_paralelas() -> None:
    """Ejecuta el ejemplo de listas paralelas y búsqueda de edad por nombre."""
    nombres = ["Angel", "Bruno", "Gali", "Angie", "Valeria"]
    edades = [28, 26, 25, 24, 27]

    print("\n--- BLOQUE 2: LISTAS PARALELAS ---")
    mostrar_listas_paralelas(nombres, edades)

    nombre_consulta = input("\nIngrese el nombre a buscar: ").strip()
    edad_encontrada = buscar_edad_por_nombre(nombres, edades, nombre_consulta)

    if edad_encontrada != -1:
        print(f"{nombre_consulta} tiene {edad_encontrada} años.")
    else:
        print(f"No se encontró a '{nombre_consulta}' en la lista.")


if __name__ == "__main__":
    ejecutar_listas_paralelas()