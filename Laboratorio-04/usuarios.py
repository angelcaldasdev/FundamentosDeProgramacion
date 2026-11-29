def buscar_por_ciudad(usuarios: list, ciudad_buscada: str) -> list:
    """Retorna una lista con los diccionarios de usuarios que coinciden con la ciudad."""
    ciudad_limpia = ciudad_buscada.strip().lower()
    coincidencias = []
    for usuario in usuarios:
        if usuario["ciudad"].strip().lower() == ciudad_limpia:
            coincidencias.append(usuario)
    return coincidencias


def ordenar_nombres_alfabeticamente(usuarios: list) -> list:
    """Retorna una nueva lista con los nombres de los usuarios ordenados alfabéticamente (Burbuja)."""
    nombres_ordenados = []
    for usuario in usuarios:
        nombres_ordenados.append(usuario["nombre"].strip())

    n = len(nombres_ordenados)
    for i in range(n - 1):
        for j in range(n - i - 1):
            if nombres_ordenados[j].lower() > nombres_ordenados[j + 1].lower():
                temporal = nombres_ordenados[j]
                nombres_ordenados[j] = nombres_ordenados[j + 1]
                nombres_ordenados[j + 1] = temporal

    return nombres_ordenados


def mostrar_usuarios(usuarios: list) -> None:
    """Imprime todos los registros de usuario con nombre, email y ciudad."""
    print("\nListado de usuarios registrados:")
    for indice, usuario in enumerate(usuarios):
        print(
            f"  [{indice}] Nombre: {usuario['nombre']} | "
            f"Email: {usuario['email']} | "
            f"Ciudad: {usuario['ciudad']}"
        )


def ejecutar_estructura_combinada() -> None:
    """Ejecuta búsqueda por ciudad y ordenamiento alfabético sobre una lista de diccionarios."""
    usuarios = [
        {"nombre": "Carlos Mendoza", "email": "carlos.mendoza@correo.com", "ciudad": "Lima"},
        {"nombre": "Ana Torres", "email": "ana.torres@correo.com", "ciudad": "Trujillo"},
        {"nombre": "Mateo Paredes", "email": "mateo.paredes@correo.com", "ciudad": "Lima"},
        {"nombre": "Lucía Quispe", "email": "lucia.quispe@correo.com", "ciudad": "Arequipa"},
        {"nombre": "Diego Rojas", "email": "diego.rojas@correo.com", "ciudad": "Lima"},
    ]

    print("\n--- BLOQUE 3: ESTRUCTURA COMBINADA, BÚSQUEDA Y ORDENAMIENTO ---")
    mostrar_usuarios(usuarios)

    ciudad_consulta = input("\nIngrese una ciudad para buscar coincidencias (ej. Lima): ").strip()
    encontrados = buscar_por_ciudad(usuarios, ciudad_consulta)

    if encontrados:
        print(f"\nUsuarios encontrados en '{ciudad_consulta}' ({len(encontrados)}):")
        for persona in encontrados:
            print(f"  - {persona['nombre']} ({persona['email']})")
    else:
        print(f"\nNo se encontraron usuarios en la ciudad '{ciudad_consulta}'.")

    nombres_orden = ordenar_nombres_alfabeticamente(usuarios)
    print("\nNombres de usuarios ordenados alfabéticamente:")
    for pos, nombre in enumerate(nombres_orden, start=1):
        print(f"  {pos}. {nombre}")


if __name__ == "__main__":
    ejecutar_estructura_combinada()