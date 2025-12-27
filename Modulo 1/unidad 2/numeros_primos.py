#Toma un pequeño reto de programación, por ejemplo, "determinar si un número es primo". 
#Intenta resolverlo en Cursor aprovechando todas las funciones:
#Escribe la función tú mismo y deja que la IA sugiera en partes (por ejemplo el loop).
#Pídele a la IA que optimice la función (quizás sugiera detener el loop antes de √n).
#Pregúntale a la IA cómo podrías probar esa función (quizá te sugiere algunos casos de prueba).
#Si introduces un error a propósito, ve si la IA lo detecta en el chat.
#Todo este ejercicio reforzará tu dominio de la interfaz y las ayudas de Cursor.
#https://en.wikipedia.org/wiki/Primality_test#Complexity wikipedia verificacion de rango de numeros primos por optimizacion
#y numero compuesto es cualquier numero que no es primo.
# Optimización automática de la función es_primo
# Cambios automáticos:
# 1. El chequeo con 2 y 3 individualmente para velocidad.
# 2. Uso del método de comprobación de los 6k ± 1 para reducir iteraciones innecesarias.
# 3. Corrige el operador '|' mal usado por 'or' en la línea de divisibilidad.
# 4. Mejor documentación inline y casos de prueba claros.

def es_primo(n):
    """
    Determina si n es un número primo.
    Optimización: Comprueba primero casos triviales y luego solo posibles divisores de la forma 6k±1 hasta √n.
    """
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False

    #Optimización: detener el loop antes de √n(Wiki)
    #for i in range(2, int(n**0.5) + 1):# (2-√n)
    #    if n % i == 0:
    #          return False
    #return True

    # Solo se comprueba hasta la raíz cuadrada de n, y solo los posibles primos de la forma 6k±1           
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

# Casos de prueba
print("5 es primo?:", es_primo(5))
print("6 es primo?:", es_primo(6))
print("11 es primo?:", es_primo(11))
print("12 es primo?:", es_primo(12))
print("13 es primo?:", es_primo(13))
print("14 es primo?:", es_primo(14))
print("15 es primo?:", es_primo(15))
print("16 es primo?:", es_primo(16))
print("17 es primo?:", es_primo(17))