import unittest
from src.funciones import contar_perdidas


class TestContarPerdidas(unittest.TestCase):

    def test_sin_perdidas(self):
        notas = [3.0, 4.5, 5.0]
        self.assertEqual(contar_perdidas(notas), 0)

    def test_con_perdidas(self):
        notas = [2.5, 4.0, 1.5, 3.2]
        self.assertEqual(contar_perdidas(notas), 2)

    def test_arreglo_vacio(self):
        notas = []
        self.assertEqual(contar_perdidas(notas), 0)


if __name__ == "__main__":
    unittest.main()