"""Script principal para procesar registros de personas."""

from procesador.escritura import guardar_csv
from procesador.lectura import leer_json


def clasificar_edad(edad):
    """Clasifica una edad en una categoria simple."""
    if edad < 18:
        return "Menor de edad"
    if edad < 60:
        return "Adulto"
    return "Adulto mayor"


def procesar_registros(registros):
    """Agrega una categoria de edad a cada registro valido."""
    registros_procesados = []

    for registro in registros:
        try:
            edad = int(registro["edad"])
        except (KeyError, TypeError, ValueError):
            print(f"Registro omitido por edad invalida: {registro}")
            continue

        registro_procesado = registro.copy()
        registro_procesado["categoria_edad"] = clasificar_edad(edad)
        registros_procesados.append(registro_procesado)

    return registros_procesados


def main():
    """Controla la lectura, procesamiento y escritura de registros."""
    archivo_entrada = "datos.json"
    archivo_salida = "resultados.csv"

    print("Iniciando procesamiento de registros...")
    registros = leer_json(archivo_entrada)

    if not registros:
        print("Proceso finalizado sin datos para procesar.")
        return

    registros_procesados = procesar_registros(registros)

    if guardar_csv(archivo_salida, registros_procesados):
        print("Proceso finalizado con exito.")
    else:
        print("Proceso finalizado con errores.")


if __name__ == "__main__":
    main()
