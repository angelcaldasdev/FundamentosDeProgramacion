# LabTech – Sistema modular de préstamos de equipos universitarios

Laboratorio 06 · Fundamentos de Programación · UPN

Programa de consola en Python que administra laptops, adaptadores, mouse,
cables HDMI y kits de laboratorio: registro de equipos, préstamos, devoluciones
y consulta de disponibilidad por categoría.

## Ejecución

```bash
cd Laboratorio-06
python main.py
```

Requiere Python 3.8 o superior. No usa bibliotecas externas (solo `datetime`, `json` y `pathlib`).

## Estructura

| Archivo | Responsabilidad |
|---|---|
| `main.py` | Menú principal y navegación |
| `equipos.py` | Registro y listado de equipos |
| `prestamos.py` | Préstamos y devoluciones |
| `validaciones.py` | Funciones reutilizables de validación |
| `reportes.py` | Disponibilidad por categoría |
| `persistencia.py` | Guardar y recuperar los datos en `datos_labtech.json` |

## Reglas del sistema

- No se puede prestar un código que no existe.
- No se puede prestar un equipo ya marcado como "Prestado".
- Ningún dato obligatorio puede quedar vacío (se vuelve a solicitar).
- La fecha del préstamo usa el formato `dd/mm/aaaa`.
- Los datos se guardan en `datos_labtech.json` tras registrar, prestar o devolver, y se recuperan al abrir el programa. Si el archivo no existe o está dañado, se carga el inventario de ejemplo.

## Pruebas obligatorias

| Prueba | Entrada | Resultado esperado |
|---|---|---|
| Préstamo válido | LAP-001 disponible | Préstamo registrado |
| Equipo no disponible | LAP-001 ya prestado | Rechazar préstamo |
| Código inexistente | XYZ-999 | Mostrar error |
| Dato vacío | Nombre vacío | Solicitar nuevamente |
| Devolución | LAP-001 prestado | Estado vuelve a Disponible |
| Listado por categoría | Laptops | Mostrar cantidad disponible |
| Persistencia | Prestar LAP-001, cerrar y reabrir | LAP-001 sigue en estado Prestado |