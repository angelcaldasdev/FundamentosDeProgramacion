def factorial_recursivo(numero: int) -> int:
    """Calcula el factorial de un entero no negativo de forma recursiva."""
    if numero < 0:
        raise ValueError("El número no puede ser negativo para calcular el factorial.")
    if numero <= 1:
        return 1
    return numero * factorial_recursivo(numero - 1)


def factorial_iterativo(numero: int) -> int:
    """Calcula el factorial de un entero no negativo usando un bucle for."""
    if numero < 0:
        raise ValueError("El número no puede ser negativo para calcular el factorial.")
    resultado = 1
    for factor in range(2, numero + 1):
        resultado *= factor
    return resultado


def sumar_puntajes_iterativo(entregas: list) -> int:
    """Suma los puntajes de las entregas de forma iterativa con un bucle for."""
    total = 0
    for entrega in entregas:
        total += entrega["puntaje"]
    return total


def ejecutar_comparacion(entregas: list) -> None:
    """Compara soluciones recursivas e iterativas y prueba validaciones de entrada."""
    print("\n--- COMPARACIÓN RECURSIVA VS. ITERATIVA ---")

    # 1. Comparación de sumatoria de puntajes
    suma_iter = sumar_puntajes_iterativo(entregas)
    from entregas import sumar_puntajes_recursivo
    suma_rec = sumar_puntajes_recursivo(entregas)

    print(f"Sumatoria iterativa: {suma_iter} | Sumatoria recursiva: {suma_rec}")
    print("  - Iterativa: más directa y sin crecer la pila de llamadas en listas grandes.")
    print("  - Recursiva: expresa el recorrido como 'elemento actual + resto de la lista'.")

    # 2. Comparación de factorial con validación
    try:
        n_prueba = int(input("\nIngrese un entero no negativo para probar factorial (ej. 5): "))
        fact_rec = factorial_recursivo(n_prueba)
        fact_iter = factorial_iterativo(n_prueba)
        print(f"Factorial recursivo de {n_prueba}: {fact_rec}")
        print(f"Factorial iterativo de {n_prueba}: {fact_iter}")
    except ValueError as error:
        print(f"Error controlado: {error}")


if __name__ == "__main__":
    muestra = [{"puntaje": 15}, {"puntaje": 18}, {"puntaje": 20}]
    ejecutar_comparacion(muestra)