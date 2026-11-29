from atenciones import (
    crear_solicitud,
    mostrar_menu_principal,
    mostrar_resumen_solicitudes,
    registrar_solicitud,
)
from validaciones import LONGITUD_MINIMA_CODIGO, validar_texto_obligatorio, validar_tipo_consulta


def solicitar_dato_valido(mensaje: str, longitud_minima: int = 1) -> str:
    """Solicita un texto por consola hasta que cumpla la validación mínima."""
    while True:
        valor = input(mensaje)
        if validar_texto_obligatorio(valor, longitud_minima):
            return valor.strip()
        print(f"Entrada inválida. Debe tener al menos {longitud_minima} carácter(es) y no estar vacía.")


def solicitar_tipo_valido() -> str:
    """Solicita un tipo de consulta válido hasta que coincida con las opciones."""
    while True:
        tipo = input("Tipo de consulta (matricula / pagos / constancia / plataforma / otro): ")
        if validar_tipo_consulta(tipo):
            return tipo.strip().lower()
        print("Tipo de consulta no válido. Use: matricula, pagos, constancia, plataforma u otro.")


def ejecutar_programa() -> None:
    """Coordina el programa principal manteniendo el estado en variables locales."""
    solicitudes_registradas = []
    continuar = True

    while continuar:
        mostrar_menu_principal()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            codigo = solicitar_dato_valido("Código de estudiante: ", LONGITUD_MINIMA_CODIGO)
            nombre = solicitar_dato_valido("Nombre del estudiante: ", 2)
            tipo = solicitar_tipo_valido()
            descripcion = solicitar_dato_valido("Descripción breve: ", 5)

            nueva_solicitud = crear_solicitud(codigo, nombre, tipo, descripcion)
            total = registrar_solicitud(solicitudes_registradas, nueva_solicitud)
            print(f"Solicitud registrada con prioridad '{nueva_solicitud['prioridad']}'. Total: {total}")

        elif opcion == "2":
            mostrar_resumen_solicitudes(solicitudes_registradas)

        elif opcion == "3":
            if len(solicitudes_registradas) < 3:
                print(
                    f"Aviso: la guía sugiere registrar al menos 3 solicitudes "
                    f"(actualmente llevas {len(solicitudes_registradas)})."
                )
            print("Saliendo del sistema de Soporte Académico. ¡Éxitos!")
            continuar = False

        else:
            print("Opción no válida. Intente nuevamente.")


if __name__ == "__main__":
    ejecutar_programa()