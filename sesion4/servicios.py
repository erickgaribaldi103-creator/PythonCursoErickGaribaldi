"""Separación de responsabilidades e inyección de dependencias."""
from typing import Protocol


class ProveedorPrecios(Protocol):
    def precio_de(self, producto: str) -> float: ...


class Calculadora:
    def sumar(self, a, b):
        return a + b

    def multiplicar(self, a, b):
        return a * b


class Catalogo:
    def __init__(self, precios):
        self._precios = dict(precios)

    def precio_de(self, producto):
        return self._precios[producto]


class Tienda:
    def __init__(self, proveedor: ProveedorPrecios, calculadora=None):
        # La tienda recibe sus dependencias: podemos sustituirlas por mocks.
        self.proveedor = proveedor
        self.calculadora = calculadora if calculadora is not None else Calculadora()

    def total_con_iva(self, producto, cantidad):
        if not isinstance(cantidad, int) or cantidad <= 0:
            raise ValueError("La cantidad debe ser un entero positivo.")
        precio = self.proveedor.precio_de(producto)
        subtotal = self.calculadora.multiplicar(precio, cantidad)
        impuesto = self.calculadora.multiplicar(subtotal, 0.16)
        return round(self.calculadora.sumar(subtotal, impuesto), 2)
