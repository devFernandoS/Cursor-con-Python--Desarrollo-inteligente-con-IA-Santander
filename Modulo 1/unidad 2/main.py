#Ejercicio 1 
#calcular el factorial de un numero de forma recursiva

def factorial(n):
    if n == 0: #Caso base
        return 1
    return n * factorial(n-1) #Caso recursivo

print("Factorial de 5:")
print(factorial(5))

#Ejercicio 2
#calcular el factorial de un numero de forma iterativa

def factorial_iterativo(n):
    resultado = 1
    for i in range(1, n+1):
        resultado *= i #Caso iterativo
    return resultado
print("Factorial de 5 Interativo:")
print(factorial_iterativo(5))

# ejercicio 3 - suma de los elementos de una lista de forma iterativa(Reconocimiento de patrones)
def suma_lista(lista:list)->int:
    """
    Suma los elementos de una lista de forma iterativa.
    Args:
        lista: lista de numeros enteros.
    Returns:
        int: suma de los elementos de la lista.
    """
    total = 0
    for elemento in lista:
        total += elemento
    return total

print("Suma de la lista [1, 2, 3, 4, 5]:")
print(suma_lista([1, 2, 3, 4, 5]))

# ejercicio 4 - 
# Crear una lista con los cuadrados de los n primeros números naturales 

def cuadrados_naturales(n:int)->list:
    """
    Crea una lista con los cuadrados de los n primeros números naturales.
    Args:
        n: numero de naturales.
    Returns:
        list: lista con los cuadrados de los n primeros números naturales.
    """
    return [i**2 for i in range(1, n+1)]
print("Cuadrados de los 6 primeros naturales:")
print(cuadrados_naturales(6))
