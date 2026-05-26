"""Funciones para leer registros desde archivos JSON o CSV."""

import csv
import json


def leer_json(ruta_archivo):
    """Lee una lista de registros desde un archivo JSON."""
    try:
        with open(ruta_archivo, "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)

        if not isinstance(datos, list):
            print("Error: el archivo JSON debe contener una lista de registros.")
            return []

        print(f"Datos leidos correctamente desde {ruta_archivo}")
        return datos
    except FileNotFoundError:
        print(f"Error: no se encontró el archivo {ruta_archivo}")
    except json.JSONDecodeError:
            print(f"Error: el archivo {ruta_archivo} no tiene un formato JSON valido.")
    except OSError as error:
        print(f"Error al leer {ruta_archivo}: {error}")

    return []


def leer_csv(ruta_archivo):
    """Lee registros desde un archivo CSV y los devuelve como diccionarios."""
    try:
        with open(ruta_archivo, "r", newline="", encoding="utf-8") as archivo:
            lector = csv.DictReader(archivo)
            datos = list(lector)

        print(f"Datos leidos correctamente desde {ruta_archivo}")
        return datos
    except FileNotFoundError:
        print(f"Error: no se encontró el archivo {ruta_archivo}")
    except csv.Error as error:
        print(f"Error: el archivo {ruta_archivo} no tiene un formato CSV valido: {error}")
    except OSError as error:
        print(f"Error al leer {ruta_archivo}: {error}")

    return []
