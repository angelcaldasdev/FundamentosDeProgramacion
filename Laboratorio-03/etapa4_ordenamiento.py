def ordenar_burbuja(lista_original: list) -> list:
    """Retorna una nueva lista ordenada de forma ascendente usando Bubble Sort."""
    datos = lista_original.copy()
    n = len(datos)

    for i in range(n - 1):
        for j in range(n - i - 1):
            if datos[j] > datos[j + 1]:
                temporal = datos[j]
                datos[j] = datos[j + 1]
                datos[j + 1] = temporal

    return datos


def ordenar_seleccion(lista_original: list) -> list:
    """Retorna una nueva lista ordenada de forma ascendente usando Selection Sort."""
    datos = lista_original.copy()
    n = len(datos)

    for i in range(n - 1):
        indice_minimo = i
        for j in range(i + 1, n):
            if datos[j] < datos[indice_minimo]:
                indice_minimo = j

        if indice_minimo != i:
            temporal = datos[i]
            datos[i] = datos[indice_minimo]
            datos[indice_minimo] = temporal

    return datos


def ejecutar_etapa_4() -> None:
    """Aplica Burbuja y Selección sobre una lista desordenada y compara resultados."""
    lista_desordenada = [64, 25, 12, 22, 11, 90, 34]

    print("\n--- ETAPA 4: ALGORITMOS DE ORDENAMIENTO ---")
    print(f"Lista original desordenada: {lista_desordenada}")

    resultado_burbuja = ordenar_burbuja(lista_desordenada)
    print("\n[Ordenamiento Burbuja]")
    print(f"  Antes:   {lista_desordenada}")
    print(f"  Después: {resultado_burbuja}")

    resultado_seleccion = ordenar_seleccion(lista_desordenada)
    print("\n[Ordenamiento Selección]")
    print(f"  Antes:   {lista_desordenada}")
    print(f"  Después: {resultado_seleccion}")

    print("\n[Comparación de resultados]")
    if resultado_burbuja == resultado_seleccion:
        print("Ambos algoritmos producen exactamente la misma secuencia ordenada ascendente.")
    else:
        print("Los resultados difieren; revisar la lógica de intercambio.")


if __name__ == "__main__":
    ejecutar_etapa_4()