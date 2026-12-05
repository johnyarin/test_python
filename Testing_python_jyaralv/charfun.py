# charfun.py
"""
charfun.py
Programa que determina si una cadena proporcionada por el usuario es palíndroma.
Pregunta al usuario repetidamente hasta que escriba 'salir'.

Última modificación: 21/11/2024
Autor: Gregorio Coronado Morón
Dependencias: unicodedata
"""
import unicodedata

def esPalindromo(cadena):
    """
    Verifica si una cadena es palíndroma.
    Ignora espacios, signos de puntuación, mayúsculas, tildes y diéresis.
    Devuelve True si es palíndroma, False en caso contrario.
    """
    if not isinstance(cadena, str):
        return False

    cadena_sin_tildes = unicodedata.normalize("NFD", cadena)
    cadena_sin_tildes = "".join(
        char for char in cadena_sin_tildes
        if unicodedata.category(char) != "Mn"  # Mn = marca diacrítica
    )

    cadena_limpia = "".join(
        char.lower() for char in cadena_sin_tildes if char.isalnum()
    )

    return cadena_limpia == cadena_limpia[::-1]

if __name__ == "__main__":
    while True:
        frase = input("Introduce una frase (o 'salir' para terminar): ")
        if frase.lower() == "salir":
            break
        if esPalindromo(frase):
            print("La frase es palíndroma.")
        else:
            print("La frase no es palíndroma.")