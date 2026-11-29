TIPOS_CONSULTA_VALIDOS = ("matricula", "pagos", "constancia", "plataforma", "otro")
LONGITUD_MINIMA_CODIGO = 6


def validar_texto_obligatorio(texto: str, longitud_minima: int = 1) -> bool:
    """Retorna True si el texto no está vacío y cumple la longitud mínima."""
    if texto is None:
        return False
    texto_limpio = texto.strip()
    return len(texto_limpio) >= longitud_minima


def validar_tipo_consulta(tipo_consulta: str) -> bool:
    """Retorna True si el tipo de consulta pertenece a la lista permitida."""
    if tipo_consulta is None:
        return False
    tipo_normalizado = tipo_consulta.strip().lower()
    return tipo_normalizado in TIPOS_CONSULTA_VALIDOS