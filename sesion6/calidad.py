"""Ejemplo de refactorización: misma operación, diseño más claro."""
from decimal import Decimal, ROUND_HALF_UP

TASA_IVA = Decimal("0.16")


def antes(precio, cantidad):
    # Ejemplo deliberadamente difícil de mantener: nombre genérico y número mágico.
    return precio * cantidad * 1.16


def calcular_subtotal(precio: Decimal, cantidad: int) -> Decimal:
    if precio <= 0:
        raise ValueError("El precio debe ser positivo.")
    if type(cantidad) is not int or cantidad <= 0:
        raise ValueError("La cantidad debe ser un entero positivo.")
    return precio * cantidad


def calcular_total(precio: Decimal, cantidad: int) -> Decimal:
    subtotal = calcular_subtotal(precio, cantidad)
    return (subtotal * (1 + TASA_IVA)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def ejecutar():
    print("Antes:", antes(50, 2))
    print("Después:", calcular_total(Decimal("50"), 2))
    print("Mejoras: nombres claros, constante de IVA, validaciones y redondeo monetario.")
