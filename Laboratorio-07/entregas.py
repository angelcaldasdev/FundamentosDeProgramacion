def obtener_entregas_simuladas() -> list:
    """Retorna una lista con 8 entregas digitales simuladas de estudiantes."""
    return [
        {"codigo": "N00541516", "archivo": "lab07_recursividad_final.py", "intentos": 1, "puntaje": 18, "observaciones": "Entrega completa"},
        {"codigo": "N00412098", "archivo": "entrega_v1_borrador.py", "intentos": 2, "puntaje": 14, "observaciones": "Falta probar caso vacío"},
        {"codigo": "N00398112", "archivo": "proyecto_v2_final.py", "intentos": 1, "puntaje": 19, "observaciones": "Buen caso base"},
        {"codigo": "N00487521", "archivo": "tarea_recursiva.py", "intentos": 3, "puntaje": 15, "observaciones": "Corrigió índice"},
        {"codigo": "N00510234", "archivo": "analisis_entregas_final.py", "intentos": 1, "puntaje": 17, "observaciones": "Bien documentado"},
        {"codigo": "N00455678", "archivo": "practica_v2.py", "intentos": 2, "puntaje": 16, "observaciones": "Revisión pendiente"},
        {"codigo": "N00376543", "archivo": "lab07_prueba.py", "intentos": 1, "puntaje": 12, "observaciones": "Validación incompleta"},
        {"codigo": "N00529810", "archivo": "entrega_final_v2.py", "intentos": 1, "puntaje": 20, "observaciones": "Excelente análisis"},
    ]


def sumar_puntajes_recursivo(entregas: list, indice: int = 0) -> int:
    """Suma recursivamente los puntajes desde 'indice' hasta el final de la lista."""
    if not entregas or indice >= len(entregas):
        return 0
    return entregas[indice]["puntaje"] + sumar_puntajes_recursivo(entregas, indice + 1)


def buscar_entrega_recursivo(entregas: list, codigo_buscado: str, indice: int = 0) -> dict | None:
    """Busca recursivamente una entrega por código de estudiante; retorna el dict o None."""
    if not entregas or indice >= len(entregas):
        return None
    if entregas[indice]["codigo"].strip().upper() == codigo_buscado.strip().upper():
        return entregas[indice]
    return buscar_entrega_recursivo(entregas, codigo_buscado, indice + 1)


def contar_archivos_palabra_recursivo(entregas: list, palabra_clave: str, indice: int = 0) -> int:
    """Cuenta recursivamente cuántos archivos contienen 'palabra_clave' en su nombre."""
    if not entregas or indice >= len(entregas):
        return 0
    coincide = 1 if palabra_clave.strip().lower() in entregas[indice]["archivo"].lower() else 0
    return coincide + contar_archivos_palabra_recursivo(entregas, palabra_clave, indice + 1)


def mostrar_entregas(entregas: list) -> None:
    """Muestra las entregas registradas en consola."""
    if not entregas:
        print("No hay entregas registradas.")
        return
    print("\n--- ENTREGAS DIGITALES REGISTRADAS ---")
    for i, e in enumerate(entregas, start=1):
        print(
            f"{i}. Código: {e['codigo']} | Archivo: {e['archivo']} | "
            f"Intentos: {e['intentos']} | Puntaje: {e['puntaje']} | Obs: {e['observaciones']}"
        )


if __name__ == "__main__":
    datos = obtener_entregas_simuladas()
    mostrar_entregas(datos)
    print("\nSuma recursiva de puntajes:", sumar_puntajes_recursivo(datos))
    print("Archivos con 'final':", contar_archivos_palabra_recursivo(datos, "final"))
    print("Buscar N00398112:", buscar_entrega_recursivo(datos, "N00398112"))