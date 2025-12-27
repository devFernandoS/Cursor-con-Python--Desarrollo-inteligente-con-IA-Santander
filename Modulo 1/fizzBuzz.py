"""
Este script imprime los números del 1 al 50.
Para múltiplos de 3 imprime "Fizz" en vez del número,
para múltiplos de 5 imprime "Buzz", y para múltiplos de ambos imprime "FizzBuzz".
Para todos los otros números imprime el número correspondiente.
"""

for i in range(1,51):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)