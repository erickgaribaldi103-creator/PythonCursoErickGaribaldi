"""Pruebas unitarias con unittest y Mock; también funcionan con pytest."""
import io
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock

from sesion2.funciones import calcular_precio
from sesion3.cliente_api import obtener_datos
from sesion3.archivos import guardar
from sesion4.modelos import Producto, Pedido, EntregaLocal, RecogerEnTienda
from sesion4.servicios import Calculadora, Catalogo, Tienda


class TestFunciones(unittest.TestCase):
    def test_precio_con_iva(self):
        self.assertAlmostEqual(calcular_precio(50, 3), 174)

    def test_cantidad_invalida(self):
        with self.assertRaises(ValueError):
            calcular_precio(50, 0)


class TestApi(unittest.TestCase):
    def test_api_simulada(self):
        datos = {
            "id": 1, "name": "ejemplo", "height": 7, "weight": 69,
            "types": [{"type": {"name": "planta"}}]
        }
        abrir = Mock(return_value=io.BytesIO(json.dumps(datos).encode()))
        resultado = obtener_datos("https://example.com/api", abrir=abrir)
        self.assertEqual(resultado["nombre"], "ejemplo")
        self.assertEqual(resultado["tipos"], ["planta"])
        abrir.assert_called_once_with("https://example.com/api", timeout=8)

    def test_guardar_json(self):
        with TemporaryDirectory() as carpeta:
            ruta = Path(carpeta) / "datos.json"
            guardar({"nombre": "ejemplo"}, ruta)
            self.assertEqual(json.loads(ruta.read_text()), {"nombre": "ejemplo"})


class TestObjetos(unittest.TestCase):
    def test_precio_invalido(self):
        with self.assertRaises(ValueError):
            Producto("Cuaderno", 0)

    def test_encapsulamiento(self):
        producto = Producto("Cuaderno", 45)
        producto.precio = 50
        self.assertEqual(producto.precio, 50)

    def test_entregas(self):
        producto = Producto("Cuaderno", 50)
        self.assertEqual(Pedido(producto, 2, EntregaLocal()).total(), 125)
        self.assertEqual(Pedido(producto, 2, RecogerEnTienda()).total(), 100)

    def test_total_con_iva(self):
        tienda = Tienda(Catalogo({"cuaderno": 50}))
        self.assertAlmostEqual(tienda.total_con_iva("cuaderno", 2), 116)

    def test_tienda_cantidad_invalida(self):
        with self.assertRaises(ValueError):
            Tienda(Catalogo({"cuaderno": 50})).total_con_iva("cuaderno", 0)

    def test_mock_calculadora(self):
        calculadora = Mock(spec=Calculadora)
        calculadora.multiplicar.side_effect = [100, 16]
        calculadora.sumar.return_value = 116
        tienda = Tienda(Catalogo({"cuaderno": 50}), calculadora)
        self.assertEqual(tienda.total_con_iva("cuaderno", 2), 116)
        calculadora.multiplicar.assert_any_call(50, 2)
        calculadora.multiplicar.assert_any_call(100, 0.16)
        calculadora.sumar.assert_called_once_with(100, 16)


if __name__ == "__main__":
    unittest.main()
