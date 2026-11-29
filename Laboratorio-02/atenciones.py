from validaciones import validar_texto_obligatorio, validar_tipo_consulta


def calcular_prioridad(tipo_consulta: str) -> str:
    """Retorna 'Alta', 'Media' o 'Baja' según el tipo de consulta."""
    tipo_normalizado = tipo_consulta.strip().lower()
    if tipo_normalizado in ("pagos", "plataforma"):
        return "Alta"
    if tipo_normalizado in ("matricula", "constancia"):
        return "Media"
    return "Baja"


def crear_solicitud(codigo: str, nombre: str, tipo_consulta: str, descripcion: str) -> dict:
    """Construye y retorna un diccionario con los datos de una solicitud validada."""
    codigo_limpio = codigo.strip().upper()
    nombre_limpio = nombre.strip()
    tipo_limpio = tipo_consulta.strip().lower()
    descripcion_limpia = descripcion.strip()
    prioridad = calcular_prioridad(tipo_limpio)

    solicitud = {
        "codigo": codigo_limpio,
        "nombre": nombre_limpio,
        "tipo_consulta": tipo_limpio,
        "descripcion": descripcion_limpia,
        "prioridad": prioridad,
    }
    return solicitud


def registrar_solicitud(solicitudes: list, solicitud: dict) -> int:
    """Agrega una solicitud a la lista recibida y retorna la nueva cantidad total."""
    solicitudes.append(solicitud)
    total_actual = len(solicitudes)
    return total_actual


def mostrar_menu_principal() -> None:
    """Función sin retorno que imprime las opciones del menú en consola."""
    print("\n=== SOPORTE ACADÉMICO - REGISTRO DE ATENCIONES ===")
    print("1. Registrar nueva solicitud")
    print("2. Ver resumen de solicitudes registradas")
    print("3. Salir")


def mostrar_resumen_solicitudes(solicitudes: list) -> None:
    """Función sin retorno que muestra el resumen de las solicitudes registradas."""
    cantidad = len(solicitudes)
    if cantidad == 0:
        print("\nNo hay solicitudes registradas aún.")
        return

    print(f"\n--- RESUMEN DE SOLICITUDES ({cantidad} registradas) ---")
    contador = 1
    for item in solicitudes:
        print(
            f"{contador}. Código: {item['codigo']} | "
            f"Estudiante: {item['nombre']} | "
            f"Tipo: {item['tipo_consulta']} | "
            f"Prioridad: {item['prioridad']} | "
            f"Detalle: {item['descripcion']}"
        )
        contador += 1