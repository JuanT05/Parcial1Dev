import unittest

class TestMaximaNota(unittest.TestCase):

    def test_maxima_nota_vacia(self):
        """Prueba con un arreglo vacío."""
        self.assertIsNone(maxima_nota([]), "La función debería devolver None para una lista vacía.")

    def test_maxima_nota_notas_validas(self):
        """Prueba con un arreglo de notas válidas entre 0 y 5."""
        notas = [3.5, 4.0, 2.5, 5.0]
        self.assertEqual(maxima_nota(notas), 5.0, "La máxima nota debería ser 5.0.")

    def test_maxima_nota_con_0_y_5(self):
        """Prueba con notas extremas: 0 y 5."""
        notas = [0, 5, 4, 2]
        self.assertEqual(maxima_nota(notas), 5.0, "La máxima nota debería ser 5.0.")

if __name__ == '__main__':
    unittest.main()

