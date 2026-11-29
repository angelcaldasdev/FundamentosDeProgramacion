# Laboratorio 02 — Funciones y Modularidad (Soporte Académico)

Programa de consola en Python para registrar solicitudes de orientación estudiantil, validar entradas, asignar prioridad y mostrar resúmenes aplicando diseño modular y control de alcance de variables.

## Trazabilidad de requerimientos por función

- `validar_texto_obligatorio(texto, longitud_minima)` (`validaciones.py`): Valida que el código, nombre y descripción no estén vacíos y cumplan la longitud mínima requerida.
- `validar_tipo_consulta(tipo_consulta)` (`validaciones.py`): Verifica que el tipo de consulta pertenezca a `matricula`, `pagos`, `constancia`, `plataforma` u `otro`.
- `calcular_prioridad(tipo_consulta)` (`atenciones.py`): Función con retorno que asigna la prioridad (`Alta`, `Media` o `Baja`) según el tipo de consulta.
- `crear_solicitud(codigo, nombre, tipo_consulta, descripcion)` (`atenciones.py`): Construye la estructura de datos de una solicitud normalizada.
- `registrar_solicitud(solicitudes, solicitud)` (`atenciones.py`): Agrega la solicitud a la lista compartida por referencia y retorna el total acumulado.
- `mostrar_menu_principal()` (`atenciones.py`): Función sin retorno que despliega el menú principal en consola.
- `mostrar_resumen_solicitudes(solicitudes)` (`atenciones.py`): Función sin retorno que imprime el resumen de las solicitudes registradas.
- `ejecutar_programa()` (`main.py`): Mantiene `solicitudes_registradas` como variable local del flujo principal y coordina el registro de múltiples solicitudes.