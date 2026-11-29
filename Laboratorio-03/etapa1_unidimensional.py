def ejecutar_etapa_1() -> None:
    """Explora una lista de 10 enteros: recorrido, modificación y búsqueda."""
    numeros = [12, 25, 8, 40, 15, 60, 3, 29, 50, 18]

    print("\n--- ETAPA 1: LISTA UNIDIMENSIONAL (10 ENTEROS) ---")
    print("Elementos iniciales:")
    for indice, valor in enumerate(numeros):
        print(f"Posición [{indice}]: {valor}")

    nuevo_tercer_valor = int(input("\nIngrese el nuevo valor para el tercer elemento (índice 2): "))
    numeros[2] = nuevo_tercer_valor

    print("Lista tras modificar el tercer elemento:")
    for i in range(len(numeros)):
        print(f"Posición [{i}]: {numeros[i]}")

    buscado = int(input("\nIngrese un número a buscar en la lista: "))
    if buscado in numeros:
        print(f"El número {buscado} SÍ existe en la lista.")
    else:
        print(f"El número {buscado} NO existe en la lista.")


if __name__ == "__main__":
    ejecutar_etapa_1()