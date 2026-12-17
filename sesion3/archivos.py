"""Persistencia JSON y registro de eventos."""
import json
import logging
from pathlib import Path

DIRECTORIO = Path(__file__).resolve().parent
SALIDA = DIRECTORIO / "salida"


def guardar(datos, ruta=SALIDA / "data.json"):
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text(json.dumps(datos, ensure_ascii=False, indent=2), encoding="utf-8")
    return ruta


def registrar(mensaje, nivel=logging.INFO):
    SALIDA.mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger("practica_api")
    logger.setLevel(logging.INFO)
    if not logger.handlers:
        archivo = logging.FileHandler(SALIDA / "app.log", encoding="utf-8")
        archivo.setFormatter(logging.Formatter("%(asctime)s | %(levelname)s | %(message)s"))
        logger.addHandler(archivo)
    logger.log(nivel, mensaje)
