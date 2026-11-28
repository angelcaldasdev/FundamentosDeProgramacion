"""
LABORATORIO 5 - FUNDAMENTOS DE PROGRAMACIÓN
Persistencia de datos con archivos de texto y binarios.

Ejecuta en VS Code desde la terminal:
    python laboratorio5.py

Se crean automáticamente:
    contactos.txt  -> datos legibles
    contactos.dat  -> datos en formato binario
"""

import pickle
from pathlib import Path

ARCHIVO_TEXTO = Path("contactos.txt")
ARCHIVO_BINARIO = Path("contactos.dat")

def cargar_contactos():
    """Recupera los contactos guardados en el archivo de texto."""
    contactos = []

    if not ARCHIVO_TEXTO.exists():
        return contactos

    with ARCHIVO_TEXTO.open("r", encoding="utf-8") as archivo:
        for linea in archivo:
            partes = linea.rstrip("\n").split("|")
            if len(partes) == 3:
                contactos.append({
                    "id": partes[0],
                    "nombre": partes[1],
                    "telefono": partes[2]
                })

    return contactos

def guardar_contactos(contactos):
    """Guarda los registros en texto y también en formato binario."""
    with ARCHIVO_TEXTO.open("w", encoding="utf-8") as archivo:
        for contacto in contactos:
            archivo.write(
                f'{contacto["id"]}|{contacto["nombre"]}|'
                f'{contacto["telefono"]}\n'
            )

    with ARCHIVO_BINARIO.open("wb") as archivo:
        pickle.dump(contactos, archivo)

def registrar_contacto():
    """Solicita datos al usuario y los guarda de forma persistente."""
    print("\n--- REGISTRAR NUEVO CONTACTO ---")
    nombre = input("Ingrese el nombre: ").strip()
    telefono = input("Ingrese el teléfono: ").strip()

    if not nombre or not telefono:
        print("Error: debe completar el nombre y el teléfono.")
        return

    if "|" in nombre or "|" in telefono:
        print("Error: no utilice el carácter | en los datos.")
        return

    if not telefono.isdigit():
        print("Error: el teléfono debe contener solo números.")
        return

    # Se cargan primero los datos anteriores para no perderlos.
    contactos = cargar_contactos()
    nuevo_id = str(max((int(c["id"]) for c in contactos), default=0) + 1)

    contactos.append({
        "id": nuevo_id,
        "nombre": nombre,
        "telefono": telefono
    })

    guardar_contactos(contactos)
    print(f"\n¡Contacto guardado! Se asignó el ID {nuevo_id}.")
    print("Los datos quedaron almacenados en contactos.txt y contactos.dat.")

def mostrar_contactos():
    """Lee el archivo de texto y muestra todos los contactos."""
    contactos = cargar_contactos()

    print("\n--- CONTACTOS GUARDADOS EN EL ARCHIVO DE TEXTO ---")
    if not contactos:
        print("Todavía no hay contactos registrados.")
        return

    print(f'{"ID":<5} {"NOMBRE":<25} {"TELÉFONO":<15}')
    print("-" * 45)

    for contacto in contactos:
        print(
            f'{contacto["id"]:<5} '
            f'{contacto["nombre"]:<25} '
            f'{contacto["telefono"]:<15}'
        )

    print(f"\nTotal de contactos: {len(contactos)}")


def buscar_contacto():
    """Busca contactos por nombre."""
    contactos = cargar_contactos()
    nombre_buscado = input("\nEscriba el nombre que desea buscar: ").strip().lower()

    resultados = [
        c for c in contactos
        if nombre_buscado in c["nombre"].lower()
    ]

    if resultados:
        print("\n--- RESULTADO DE LA BÚSQUEDA ---")
        for c in resultados:
            print(f'ID: {c["id"]} | Nombre: {c["nombre"]} | Teléfono: {c["telefono"]}')
    else:
        print("No se encontraron coincidencias.")


def leer_archivo_binario():
    """Recupera los registros almacenados en el archivo binario."""
    if not ARCHIVO_BINARIO.exists():
        print("\nTodavía no existe el archivo binario. Registre un contacto primero.")
        return

    with ARCHIVO_BINARIO.open("rb") as archivo:
        contactos = pickle.load(archivo)

    print("\n--- DATOS RECUPERADOS DEL ARCHIVO BINARIO ---")
    if not contactos:
        print("El archivo binario no contiene registros.")
    else:
        for c in contactos:
            print(f'ID: {c["id"]} | Nombre: {c["nombre"]} | Teléfono: {c["telefono"]}')

    print(f"Total recuperado: {len(contactos)}")

def menu():
    """Mantiene el programa activo hasta que el usuario elija salir."""
    while True:
        print("\n" + "=" * 43)
        print("       SISTEMA DE GESTIÓN DE CONTACTOS")
        print("             LABORATORIO 5")
        print("=" * 43)
        print("1. Registrar contacto")
        print("2. Mostrar contactos (archivo TXT)")
        print("3. Buscar contacto")
        print("4. Leer contactos (archivo binario)")
        print("5. Salir")
        
        opcion = input("\nSeleccione una opción: ").strip()

        if opcion == "1":
            registrar_contacto()
        elif opcion == "2":
            mostrar_contactos()
        elif opcion == "3":
            buscar_contacto()
        elif opcion == "4":
            leer_archivo_binario()
        elif opcion == "5":
            print("\nPrograma finalizado. Los datos permanecen guardados.")
            break
        else:
            print("\nOpción no válida. Seleccione del 1 al 5.")
            
if __name__ == "__main__":
                menu()