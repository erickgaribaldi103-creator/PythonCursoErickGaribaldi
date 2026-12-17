import unittest
from decimal import Decimal
from sesion6.calidad import calcular_total
from sesion11.ia import construir_prompt, revisar_resultado

class TestCalidad(unittest.TestCase):
    def test_total(self):
        self.assertEqual(calcular_total(Decimal("50"),2), Decimal("116.00"))
    def test_redondeo(self):
        self.assertEqual(calcular_total(Decimal("10.01"),1), Decimal("11.61"))
    def test_validacion(self):
        with self.assertRaises(ValueError):
            calcular_total(Decimal("10"),0)

class TestIA(unittest.TestCase):
    def test_prompt_contiene_criterios(self):
        self.assertIn("Criterios de aceptación: pruebas", construir_prompt("función","Python","pruebas"))
    def test_revision_pendiente(self):
        self.assertEqual(revisar_resultado(True,False,True),["Pruebas ejecutadas"])
        self.assertEqual(revisar_resultado(True,True,True),[])
