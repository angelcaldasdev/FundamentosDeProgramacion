"""
prestamos.py
Registro de préstamos y devoluciones de equipos.
"""
from equipos import lista_equipos, ESTADO_DISPONIBLE, ESTADO_PRESTADO
from validaciones import (
    limpiar_texto,
    solicitar_dato_obligatorio,
    solicitar_fecha_valida,
    validar_codigo_existente,
)

# Historial de préstamos: cada uno guarda código, estudiante, fecha y si fue devuelto.
lista_prestamos = []


def prestar_equipo(codigo, estudiante, fecha):
    """
    Lógica del préstamo. Devuelve (exito, mensaje).
    Orden de validaciones: datos vacíos -> código existe -> equipo disponible.
    """
    codigo = limpiar_texto(codigo).upper()
    estudiante = limpiar_texto(estudiante)

    if codigo == "" or estudiante == "" or limpiar_texto(fecha) == "":
        return False, "Todos los datos son obligatorios."

    equipo = validar_codigo_existente(codigo, lista_equipos)
    if equipo is None:
        return False, f"El código {codigo} no existe en el inventario."
    if equipo["estado"] != ESTADO_DISPONIBLE:
        return False, f"El equipo {codigo} no está disponible (ya fue prestado)."

    equipo["estado"] = ESTADO_PRESTADO
    lista_prestamos.append({
        "codigo": codigo,
        "estudiante": estudiante,
        "fecha": fecha,
        "devuelto": False,
    })
    return True, f"Préstamo registrado: {codigo} para {estudiante} ({fecha})."


def devolver_equipo_codigo(codigo):
    """Lógica de la devolución. Devuelve (exito, mensaje)."""
    codigo = limpiar_texto(codigo).upper()
    if codigo == "":
        return False, "El código es obligatorio."

    equipo = validar_codigo_existente(codigo, lista_equipos)
    if equipo is None:
        return False, f"El código {codigo} no existe en el inventario."
    if equipo["estado"] != ESTADO_PRESTADO:
        return False, f"El equipo {codigo} no está prestado; no requiere devolución."

    equipo["estado"] = ESTADO_DISPONIBLE
    for prestamo in lista_prestamos:
        if prestamo["codigo"] == codigo and not prestamo["devuelto"]:
            prestamo["devuelto"] = True
    return True, f"Devolución registrada: {codigo} vuelve a estar disponible."


def registrar_prestamo():
    """Pide los datos por consola y registra un préstamo."""
    print("\n--- REGISTRAR PRÉSTAMO ---")
    codigo = solicitar_dato_obligatorio("Código del equipo: ")
    # Se valida el código antes de pedir más datos, para no hacer perder tiempo.
    equipo = validar_codigo_existente(codigo, lista_equipos)
    if equipo is None:
        print(f"  [ERROR] El código {codigo.upper()} no existe en el inventario.")
        return
    if equipo["estado"] != ESTADO_DISPONIBLE:
        print(f"  [ERROR] El equipo {equipo['codigo']} no está disponible (ya fue prestado).")
        return
    estudiante = solicitar_dato_obligatorio("Nombre del estudiante: ")
    fecha = solicitar_fecha_valida("Fecha del préstamo (dd/mm/aaaa): ")
    exito, mensaje = prestar_equipo(codigo, estudiante, fecha)
    prefijo = "[OK]" if exito else "[ERROR]"
    print(f"  {prefijo} {mensaje}")


def devolver_equipo():
    """Pide el código por consola y registra la devolución."""
    print("\n--- DEVOLVER EQUIPO ---")
    codigo = solicitar_dato_obligatorio("Código del equipo a devolver: ")
    exito, mensaje = devolver_equipo_codigo(codigo)
    prefijo = "[OK]" if exito else "[ERROR]"
    print(f"  {prefijo} {mensaje}")