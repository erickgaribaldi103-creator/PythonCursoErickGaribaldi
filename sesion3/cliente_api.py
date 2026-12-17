"""Consulta de una API pública mediante la biblioteca estándar."""
import json
from urllib.request import urlopen

URL = "https://pokeapi.co/api/v2/pokemon/1/"


def obtener_datos(url=URL, abrir=urlopen):
    # Inyectar la función abrir permite simular la red durante las pruebas.
    with abrir(url, timeout=8) as respuesta:
        datos = json.load(respuesta)
    return resumir(datos)


def resumir(datos):
    return {
        "id": datos["id"],
        "nombre": datos["name"],
        "altura_dm": datos["height"],
        "peso_hg": datos["weight"],
        "tipos": [elemento["type"]["name"] for elemento in datos["types"]],
    }
