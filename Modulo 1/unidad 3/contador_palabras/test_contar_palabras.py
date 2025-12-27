import unittest

from contador import contar_palabras  # Ajusta el importe si usas módulos diferentes

class TestContarPalabras(unittest.TestCase):
    def test_caso_simple(self):
        texto = "Hola mundo"
        self.assertEqual(contar_palabras(texto), 2)

    def test_con_signos(self):
        texto = "¡Hola! Esto es una prueba, prueba de contar palabras."
        self.assertEqual(contar_palabras(texto), 9)

    def test_numeros_y_palabras(self):
        texto = "123 Python 456. Python es 789 fácil."
        self.assertEqual(contar_palabras(texto), 7)

    def test_vacio(self):
        texto = ""
        self.assertEqual(contar_palabras(texto), 0)

if __name__ == "__main__":
    unittest.main()