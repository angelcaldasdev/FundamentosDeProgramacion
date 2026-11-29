def ejecutar_manipulacion_cadenas() -> None:
    """Aplica subcadena, búsqueda, reemplazo y división sobre una cadena de texto."""
    texto_original = "Fundamentos de Programacion en Python para resolver problemas reales"

    print("\n--- BLOQUE 1: MANIPULACIÓN DE CADENAS ---")
    print(f"Texto original: {texto_original}")

    # 1. Obtener una subcadena (por ejemplo, del índice 0 al 11 -> "Fundamentos")
    subcadena = texto_original[0:11]
    print(f"Subcadena [0:11]: '{subcadena}'")

    # 2. Buscar una palabra con find()
    palabra_buscar = input("Ingrese una palabra a buscar en el texto: ").strip()
    posicion = texto_original.lower().find(palabra_buscar.lower())
    if posicion != -1:
        print(f"La palabra '{palabra_buscar}' se encontró en la posición {posicion}.")
    else:
        print(f"La palabra '{palabra_buscar}' NO se encontró en el texto.")

    # 3. Reemplazar una palabra por otra con replace()
    palabra_antigua = input("Ingrese la palabra a reemplazar (ej. Python): ").strip()
    palabra_nueva = input("Ingrese la nueva palabra (ej. Java): ").strip()
    texto_reemplazado = texto_original.replace(palabra_antigua, palabra_nueva)
    print(f"Texto con reemplazo: {texto_reemplazado}")

    # 4. Separar el texto en partes con split()
    partes = texto_original.split(" ")
    print(f"Texto separado por espacios ({len(partes)} partes): {partes}")


if __name__ == "__main__":
    ejecutar_manipulacion_cadenas()