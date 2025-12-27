def calculardores():
    """
    Función principal de una calculadora interactiva por consola.
    Permite al usuario seleccionar una operación matemática básica (suma, resta, multiplicación o división)
    e ingresar dos operandos. Muestra el resultado tras cada operación y continúa pidiendo operaciones
    hasta que el usuario introduzca 'salir'.
    """
    print("Ingrese la operacion a realizar\n")
    print("S->suma")
    print("R->resta")
    print("M->multiplicar")
    print("D->division")
    print("salir|Salir->Terminar")
    operacion= input()
 

    while operacion.lower() != "salir":
        print("ingresa los Operadores\n")
        operador1 = int(input("Ingrese Operador 1\n"))
        operador2 = int(input("Ingrese Operador 2\n"))
        Resultado=0
        if operacion.upper()== "S":
         # suma
            Resultado=sumar(operador1,operador2)
        elif operacion.upper() == "R":
         # resta
            Resultado=restar(operador1,operador2)
        
        elif operacion.upper() == "M":
         # Multiplicacion
            Resultado=multiplicar(operador1,operador2)
        elif operacion.upper() == "D":
         # Divicion
            Resultado=dividir(operador1,operador2)
        else:
            print("Operacion no encontrada",operacion) 

        print("Operacion terminada, resultado",Resultado)  
        print("Ingrese la operacion a realizar\n")   
        operacion= input()

    print("Calculadora terminada")


def multiplicar(n,n2)->int:
    return n*n2

def sumar(n,n2)->int:
    return n+n2
def restar(n,n2)->int:
    return n-n2

def dividir(n,n2)->float:
    if(n2==0):
        print("NO ES POSIBLE DIVIDIR POR 0")
        return -1
    return n/n2    

calculardores()