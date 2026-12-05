"""
test_charfun.py
Suite de pruebas unitarias para la función esPalindromo del módulo charfun.

Se comprueban palíndromos, con mayúsculas, con espacios y puntuación,
con tildes y diéresis, cadenas que NO son palíndromas, cadenas sin letras
y entradas que no son de tipo str.

Uso:
    python3 -m unittest test_charfun.py -v

Dependencias: unittest (estándar) y charfun.
"""

import unittest
from charfun import esPalindromo

class TestEsPalindromo(unittest.TestCase):
    def test_palindromos_simples(self):    # Función para determinar si la cadena es palíndroma simple
        casos = [
            "ana",
            "reconocer",
            "oso",
            "radar",
            "a",
            "",
        ]
        for caso in casos:
            with self.subTest(cadena=caso):
                self.assertEqual(esPalindromo(caso), True)

    def test_palindromos_con_mayusculas(self):   # Función para determinar si la cadena es palíndroma con mayúsculas
        casos = [
            "Ana",
            "ReConoCer",
            "OSO",
            "Radar",
        ]
        for caso in casos:
            with self.subTest(cadena=caso):
                self.assertEqual(esPalindromo(caso), True)

    def test_palindromos_con_espacios_y_puntuacion(self):    # Función para determinar si la cadena es palíndroma, usando espacios y signos de puntuación
        casos = [
            "Dábale arroz a la zorra el abad",
            "¿Dábale arroz a la zorra el abad?",
            "Anita lava la tina",
            "A man, a plan, a canal: Panama",
            "¡Anita, lava la tina!",
        ]
        for caso in casos:
            with self.subTest(cadena=caso):
                self.assertEqual(esPalindromo(caso), True)

    def test_palindromos_con_tildes_y_dieresis(self):       # Función para determinar si la cadena es palíndroma con tíldes y dieresis
        casos = [
            "Dábale arroz a la zorra el abad",  # lleva á
            "Sé verlas al revés",               # lleva é
            "Isaac no ronca así",               # lleva í
        ]
        for caso in casos:
            with self.subTest(cadena=caso):
                self.assertEqual(esPalindromo(caso), True)

    def test_no_palindromos(self):                          # Función para determinar que la cadena no es palíndroma
        casos = [
            "hola",
            "python",
            "esto no es un palíndromo",
            "abc",
            "Ana tiene una manzana",
        ]
        for caso in casos:
            with self.subTest(cadena=caso):
                self.assertEqual(esPalindromo(caso), False)

    def test_cadenas_sin_letras(self):                      # Función para testear entradas vacías o sin vocales y consonantes
        casos = [
            "   ",
            "!!!",
            "¿?¡!",
            "12321",
            "12345",
        ]
        for caso in casos:
            with self.subTest(cadena=caso):
                esperado = caso in ("   ", "!!!", "¿?¡!", "12321")
                self.assertEqual(esPalindromo(caso), esperado)

    def test_entrada_no_string(self):                       # Función para comprobar que no se rompa al introducir algo distinto a una cadena
        casos = [None, 123, 12.5, ["a", "n", "a"], ("a", "n", "a")]
        for caso in casos:
            with self.subTest(valor=caso):
                self.assertEqual(esPalindromo(caso), False)

    def test_cadena_larga_palindroma(self):
        cadena = "a" * 1000
        self.assertEqual(esPalindromo(cadena), True)


if __name__ == "__main__":
    unittest.main()