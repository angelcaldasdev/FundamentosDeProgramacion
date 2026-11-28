"""
validaciones.py
Funciones reutilizables de validación del sistema LabTech.
Estas funciones son invocadas desde equipos.py, prestamos.py y reportes.py,
por lo que cualquier mejora aquí beneficia a todo el programa.
"""
from datetime import datetime


def limpiar_texto(texto):
    """Quita espacios sobrantes al inicio, al final y entre palabras."""
    return " ".join(texto.strip().split())


def es_dato_vacio(texto):
    """Devuelve True si el texto está vacío o solo contiene espacios."""
    return limpiar_texto(texto) == ""


def solicitar_dato_obligatorio(mensaje):
    """
    Pide un dato por consola y repite la pregunta mientras esté vacío.
    Se reutiliza para código, nombre, categoría, estudiante y fecha.
    """
    while True:
        dato = limpiar_texto(input(mensaje))
        if es_dato_vacio(dato):
            print("  [ERROR] Este dato no puede estar vacío. Intente nuevamente.")
        else:
            return dato


def validar_codigo_existente(codigo, lista_equipos):
    """
    Busca un código en la lista de equipos (sin distinguir mayúsculas).
    Devuelve el diccionario del equipo si existe, o None si no existe.
    Se usa al registrar (evitar duplicados), prestar y devolver.
    """
    codigo_buscado = limpiar_texto(codigo).upper()
    for equipo in lista_equipos:
        if equipo["codigo"] == codigo_buscado:
            return equipo
    return None


def validar_fecha_simple(texto_fecha):
    """Valida que la fecha tenga el formato dd/mm/aaaa y sea una fecha real."""
    try:
        datetime.strptime(texto_fecha, "%d/%m/%Y")
        return True
    except ValueError:
        return False


def solicitar_fecha_valida(mensaje):
    """Pide una fecha dd/mm/aaaa y repite la pregunta hasta que sea válida."""
    while True:
        fecha = solicitar_dato_obligatorio(mensaje)
        if validar_fecha_simple(fecha):
            return fecha
        print("  [ERROR] Fecha no válida. Use el formato dd/mm/aaaa (ej. 28/11/2026).")