"""Ejecuta una petición REST o una demostración con datos locales."""
import argparse
import json
import logging
from urllib.error import URLError
from .cliente_api import obtener_datos, resumir
from .archivos import DIRECTORIO, guardar, registrar


def ejecutar(en_linea=False):
    try:
        if en_linea:
            datos = obtener_datos()
            origen = "API en línea"
        else:
            datos = resumir(json.loads((DIRECTORIO / "ejemplo.json").read_text(encoding="utf-8")))
            origen = "Archivo local de ejemplo (sin conexión)"
        ruta = guardar(datos)
        registrar(f"Datos guardados. Origen: {origen}")
        print(f"Origen: {origen}")
        print(json.dumps(datos, indent=2, ensure_ascii=False))
        print(f"Resultado guardado en {ruta}")
    except (URLError, TimeoutError, OSError, ValueError, KeyError) as error:
        print(f"No se pudo obtener o guardar la información: {error}")
        try:
            registrar(str(error), logging.ERROR)
        except OSError:
            pass


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Práctica de consumo de API REST.")
    parser.add_argument("--online", action="store_true", help="Hacer una consulta HTTPS real.")
    ejecutar(parser.parse_args().online)
