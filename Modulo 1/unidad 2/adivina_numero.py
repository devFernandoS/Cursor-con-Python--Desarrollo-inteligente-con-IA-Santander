#juego de adivinar el numero
#Pront Crear un juego en Python donde el usuario adivina un número entre 1 y 100, con un máximo de 5 intentos y pistas de 'mayor' o 'menor'.
import random

numero_secreto = random.randint(1, 100)
intentos = 0
limite_intentos = 5

print("Bienvenido al juego de adivinar el número!")
print("Tienes 5 intentos para adivinar un número entre 1 y 100.")

while intentos < limite_intentos:
    try:
        intento = int(input(f"Intento {intentos + 1}: Ingresa tu número: "))
    except ValueError: #evita error de tipo de dato ingresado por usuario
        print("Por favor, ingresa un número entero válido.")
        continue

    intentos += 1

    if intento == numero_secreto:
        print(f"¡Felicidades! Has adivinado el número en {intentos} intento(s).")
        break
    elif intento < numero_secreto:
        print("El número es mayor.")
    else:
        print("El número es menor.")
else:
    print(f"Lo siento, has agotado tus {limite_intentos} intentos. El número era {numero_secreto}.")
