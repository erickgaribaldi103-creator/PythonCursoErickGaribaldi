"""Encapsulamiento, herencia, polimorfismo y composición."""
from abc import ABC, abstractmethod


class Producto:
    def __init__(self, nombre, precio):
        if not nombre.strip():
            raise ValueError("El producto debe tener un nombre.")
        self.nombre = nombre
        self.precio = precio

    @property
    def precio(self):
        return self._precio

    @precio.setter
    def precio(self, valor):
        if valor <= 0:
            raise ValueError("El precio debe ser mayor que cero.")
        self._precio = valor

    def __str__(self):
        return f"{self.nombre}: ${self.precio:.2f}"


class Entrega(ABC):
    @abstractmethod
    def costo_envio(self):
        """Cada tipo de entrega calcula su costo."""


class EntregaLocal(Entrega):
    def costo_envio(self):
        return 25.0


class RecogerEnTienda(Entrega):
    def costo_envio(self):
        return 0.0


class Pedido:
    # Composición: un pedido contiene un producto y una modalidad de entrega.
    def __init__(self, producto, cantidad, entrega):
        if not isinstance(cantidad, int) or cantidad <= 0:
            raise ValueError("La cantidad debe ser un entero positivo.")
        self.producto = producto
        self.cantidad = cantidad
        self.entrega = entrega

    def total(self):
        return self.producto.precio * self.cantidad + self.entrega.costo_envio()
