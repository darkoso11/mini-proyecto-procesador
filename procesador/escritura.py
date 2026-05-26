"""Funciones para guardar registros procesados en archivos JSON o CSV."""

import csv
import json


def guardar_json(ruta_archivo, datos):
    """Guarda una lista de registros en un archivo JSON."""
    try:
        with open(ruta_archivo, "w", encoding="utf-8") as archivo:
            json.dump(datos, archivo, ensure_ascii=False, indent=4)

        print(f"Datos procesados y guardados en {ruta_archivo}")
        return True
    except OSError as error:
        print(f"Error al guardar {ruta_archivo}: {error}")
        return False


def guardar_csv(ruta_archivo, datos):
    """Guarda una lista de diccionarios en un archivo CSV."""
    if not datos:
        print("Error: no hay datos para guardar.")
        return False

    encabezados = list(datos[0].keys())

    try:
        with open(ruta_archivo, "w", newline="", encoding="utf-8") as archivo:
            escritor = csv.DictWriter(archivo, fieldnames=encabezados)
            escritor.writeheader()
            escritor.writerows(datos)

        print(f"Datos procesados y guardados en {ruta_archivo}")
        return True
    except PermissionError:
        print(
            f"Error: no se pudo guardar {ruta_archivo}. "
            "Cierra el archivo si esta abierto en Excel u otro programa."
        )
        return False
    except OSError as error:
        print(f"Error al guardar {ruta_archivo}: {error}")
        return False
