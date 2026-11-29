def ejecutar_etapa_2() -> None:
    """Crea una matriz 3x3, la llena por consola, la muestra y calcula su suma total."""
    filas = 3
    columnas = 3
    matriz = []

    print("\n--- ETAPA 2: MATRIZ BIDIMENSIONAL (3x3) ---")
    for i in range(filas):
        fila_actual = []
        for j in range(columnas):
            valor = int(input(f"Ingrese el entero para la posición [{i}][{j}]: "))
            fila_actual.append(valor)
        matriz.append(fila_actual)

    print("\nMatriz 3x3 ingresada:")
    suma_total = 0
    for i in range(len(matriz)):
        linea = ""
        for j in range(len(matriz[i])):
            elemento = matriz[i][j]
            suma_total += elemento
            linea += f"{elemento:5d} "
        print(linea)

    print(f"\nSuma total de los elementos de la matriz: {suma_total}")


if __name__ == "__main__":
    ejecutar_etapa_2()