def mostrar_menu_etapa_3() -> None:
    """Muestra las opciones disponibles para operar sobre la lista dinámica."""
    print("\n--- ETAPA 3: OPERACIONES SOBRE LISTA DINÁMICA ---")
    print("1. Insertar un elemento al final")
    print("2. Eliminar un elemento por posición")
    print("3. Buscar un valor y mostrar su posición")
    print("4. Mostrar la lista actualizada")
    print("5. Volver / Salir")


def insertar_al_final(lista: list, valor: int) -> None:
    """Agrega un valor entero al final de la lista."""
    lista.append(valor)
    print(f"Elemento {valor} insertado al final.")


def eliminar_por_posicion(lista: list, posicion: int) -> bool:
    """Elimina el elemento en la posición indicada si el índice es válido."""
    if not lista:
        print("La lista está vacía; no hay elementos para eliminar.")
        return False
    if posicion < 0 or posicion >= len(lista):
        print(f"Posición inválida. Debe estar entre 0 y {len(lista) - 1}.")
        return False
    eliminado = lista.pop(posicion)
    print(f"Elemento {eliminado} eliminado de la posición [{posicion}].")
    return True


def buscar_posiciones(lista: list, valor: int) -> list:
    """Retorna una lista con todos los índices donde aparece el valor buscado."""
    posiciones = []
    for indice, elemento in enumerate(lista):
        if elemento == valor:
            posiciones.append(indice)
    return posiciones


def mostrar_lista(lista: list) -> None:
    """Imprime los elementos actuales de la lista junto con sus índices."""
    if not lista:
        print("La lista actual está vacía: []")
        return
    print("Lista actualizada:")
    for indice, valor in enumerate(lista):
        print(f"  [{indice}] -> {valor}")


def ejecutar_etapa_3() -> None:
    """Ejecuta el bucle interactivo de operaciones sobre una lista dinámica."""
    elementos = [10, 25, 40, 25, 60]
    activo = True

    while activo:
        mostrar_menu_etapa_3()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            nuevo_valor = int(input("Ingrese el número entero a insertar al final: "))
            insertar_al_final(elementos, nuevo_valor)
        elif opcion == "2":
            mostrar_lista(elementos)
            pos = int(input("Ingrese la posición (índice) a eliminar: "))
            eliminar_por_posicion(elementos, pos)
        elif opcion == "3":
            buscado = int(input("Ingrese el número a buscar: "))
            encontrados = buscar_posiciones(elementos, buscado)
            if encontrados:
                print(f"El valor {buscado} se encuentra en la(s) posición(es): {encontrados}")
            else:
                print(f"El valor {buscado} no existe en la lista.")
        elif opcion == "4":
            mostrar_lista(elementos)
        elif opcion == "5":
            activo = False
        else:
            print("Opción inválida. Intente nuevamente.")


if __name__ == "__main__":
    ejecutar_etapa_3()