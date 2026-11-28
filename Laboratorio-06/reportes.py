"""
reportes.py
Disponibilidad de equipos por categoría.
"""
from equipos import lista_equipos, ESTADO_DISPONIBLE
from validaciones import solicitar_dato_obligatorio, limpiar_texto


def contar_por_categoria():
    """
    Devuelve un diccionario {categoria: [disponibles, total]}.
    Ejemplo: {"Laptops": [2, 3], "Mouse": [2, 2]}
    """
    resumen = {}
    for equipo in lista_equipos:
        categoria = equipo["categoria"]
        if categoria not in resumen:
            resumen[categoria] = [0, 0]
        resumen[categoria][1] += 1
        if equipo["estado"] == ESTADO_DISPONIBLE:
            resumen[categoria][0] += 1
    return resumen


def contar_disponibles_de_categoria(nombre_categoria):
    """
    Cuenta los equipos de una categoría (sin distinguir mayúsculas).
    Devuelve (disponibles, total) o None si la categoría no existe.
    """
    buscada = limpiar_texto(nombre_categoria).lower()
    for categoria, (disponibles, total) in contar_por_categoria().items():
        if categoria.lower() == buscada:
            return disponibles, total
    return None


def consultar_disponibilidad_por_categoria():
    """Muestra el resumen general y consulta una categoría puntual."""
    print("\n--- DISPONIBILIDAD POR CATEGORÍA ---")
    resumen = contar_por_categoria()
    if not resumen:
        print("  No hay equipos registrados.")
        return
    print("Categorías registradas: " + ", ".join(resumen.keys()))
    nombre = solicitar_dato_obligatorio("Categoría a consultar: ")
    resultado = contar_disponibles_de_categoria(nombre)
    if resultado is None:
        print(f"  [ERROR] La categoría '{nombre}' no existe.")
        return
    disponibles, total = resultado
    print(f"  [OK] {nombre.capitalize()}: {disponibles} disponible(s) de {total} en total.")