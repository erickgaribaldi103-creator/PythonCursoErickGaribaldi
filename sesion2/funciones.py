"""Funciones reutilizables, excepciones y decoradores."""
from datetime import datetime
from functools import wraps


def registrar_ejecucion(funcion):
    """Un decorador envuelve una función sin cambiar su resultado."""
    @wraps(funcion)
    def envoltura(*args, **kwargs):
        print(f"[{datetime.now():%H:%M:%S}] Inicio: {funcion.__name__}")
        try:
            return funcion(*args, **kwargs)
        finally:
            print(f"[{datetime.now():%H:%M:%S}] Fin: {funcion.__name__}")
    return envoltura


@registrar_ejecucion
def calcular_precio(precio, cantidad=1, iva=0.16):
    if precio < 0 or cantidad <= 0 or iva < 0:
        raise ValueError("Precio e IVA no negativos; cantidad positiva.")
    return round(precio * cantidad * (1 + iva), 2)


def ejecutar():
    try:
        print(f"Total de tres productos de $50 con IVA: ${calcular_precio(50, 3):.2f}")
        calcular_precio(50, 0)
    except ValueError as error:
        print(f"Validación: {error}")


if __name__ == "__main__":
    ejecutar()
