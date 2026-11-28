"""
equipos.py
Registro y listado de equipos del laboratorio LabTech.
"""
from validaciones import (
    limpiar_texto,
    solicitar_dato_obligatorio,
    validar_codigo_existente,
)

ESTADO_DISPONIBLE = "Disponible"
ESTADO_PRESTADO = "Prestado"

# Lista en memoria: cada equipo es un diccionario con 4 campos.
lista_equipos = []


def cargar_equipos_iniciales():
    """Carga un inventario de ejemplo para poder probar el programa."""
    datos_iniciales = [
        ("LAP-001", "Laptop Lenovo ThinkPad", "Laptops"),
        ("LAP-002", "Laptop HP ProBook", "Laptops"),
        ("LAP-003", "Laptop Dell Inspiron", "Laptops"),
        ("ADP-001", "Adaptador USB-C a HDMI", "Adaptadores"),
        ("MOU-001", "Mouse óptico Logitech", "Mouse"),
        ("MOU-002", "Mouse inalámbrico", "Mouse"),
        ("HDM-001", "Cable HDMI 2 metros", "Cables HDMI"),
        ("KIT-001", "Kit básico de electrónica", "Kits"),
    ]
    for codigo, nombre, categoria in datos_iniciales:
        agregar_equipo(codigo, nombre, categoria)


def agregar_equipo(codigo, nombre, categoria):
    """
    Lógica de registro (sin input/print de datos) para poder probarla.
    Devuelve una tupla (exito, mensaje).
    """
    codigo = limpiar_texto(codigo).upper()
    nombre = limpiar_texto(nombre)
    categoria = limpiar_texto(categoria)

    if codigo == "" or nombre == "" or categoria == "":
        return False, "Todos los datos son obligatorios."
    if validar_codigo_existente(codigo, lista_equipos) is not None:
        return False, f"El código {codigo} ya está registrado."

    lista_equipos.append({
        "codigo": codigo,
        "nombre": nombre,
        "categoria": categoria,
        "estado": ESTADO_DISPONIBLE,
    })
    return True, f"Equipo {codigo} registrado correctamente."


def registrar_equipo():
    """Pide los datos por consola y registra un equipo nuevo."""
    print("\n--- REGISTRAR EQUIPO ---")
    codigo = solicitar_dato_obligatorio("Código del equipo (ej. LAP-004): ")
    nombre = solicitar_dato_obligatorio("Nombre del equipo: ")
    categoria = solicitar_dato_obligatorio("Categoría (ej. Laptops, Mouse): ")
    exito, mensaje = agregar_equipo(codigo, nombre, categoria)
    prefijo = "[OK]" if exito else "[ERROR]"
    print(f"  {prefijo} {mensaje}")


def imprimir_tabla_equipos(equipos):
    """Muestra una lista de equipos en formato de tabla."""
    print(f"{'CÓDIGO':<10}{'NOMBRE':<28}{'CATEGORÍA':<14}{'ESTADO':<12}")
    print("-" * 64)
    for equipo in equipos:
        print(f"{equipo['codigo']:<10}{equipo['nombre']:<28}"
              f"{equipo['categoria']:<14}{equipo['estado']:<12}")


def listar_equipos_disponibles():
    """Muestra solo los equipos con estado Disponible."""
    print("\n--- EQUIPOS DISPONIBLES ---")
    disponibles = [e for e in lista_equipos if e["estado"] == ESTADO_DISPONIBLE]
    if not disponibles:
        print("  No hay equipos disponibles en este momento.")
        return
    imprimir_tabla_equipos(disponibles)
    print(f"\nTotal disponibles: {len(disponibles)}")


def mostrar_todos_los_equipos():
    """Muestra el inventario completo con su estado."""
    print("\n--- TODOS LOS EQUIPOS ---")
    if not lista_equipos:
        print("  No hay equipos registrados.")
        return
    imprimir_tabla_equipos(lista_equipos)
    print(f"\nTotal registrados: {len(lista_equipos)}")