"""
persistencia.py
Guarda y recupera los equipos y préstamos en un archivo JSON,
para que los datos sobrevivan al cerrar el programa.
"""
import json
from pathlib import Path

from equipos import lista_equipos
from prestamos import lista_prestamos

# El archivo se guarda junto a este módulo, sin importar desde dónde se ejecute.
ARCHIVO_DATOS = Path(__file__).parent / "datos_labtech.json"


def guardar_datos():
    """Escribe equipos y préstamos en el archivo JSON."""
    datos = {"equipos": lista_equipos, "prestamos": lista_prestamos}
    with open(ARCHIVO_DATOS, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, ensure_ascii=False, indent=4)


def cargar_datos():
    """
    Lee el archivo JSON y llena las listas del programa.
    Devuelve True si se cargaron datos, False si no existe o está dañado.
    """
    if not ARCHIVO_DATOS.exists():
        return False
    try:
        with open(ARCHIVO_DATOS, "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)
        equipos_leidos = datos["equipos"]
        prestamos_leidos = datos["prestamos"]
    except (json.JSONDecodeError, KeyError, OSError):
        print("  [AVISO] No se pudo leer el archivo de datos; se usará el inventario inicial.")
        return False

    # Se modifican las listas existentes (no se reasignan), porque otros
    # módulos ya importaron esas mismas listas.
    lista_equipos.clear()
    lista_equipos.extend(equipos_leidos)
    lista_prestamos.clear()
    lista_prestamos.extend(prestamos_leidos)
    return True