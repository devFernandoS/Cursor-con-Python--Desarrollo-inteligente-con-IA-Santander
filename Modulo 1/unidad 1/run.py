#Ejecucion de codigo rapidamente py "./run.py" o python3 "./run.py"
#Ejercicio 1 
print("Hola, mundo")

# Itera 10 veces del 0 al 9 e imprime cada número; además muestra si el número es par o impar.
for i in range(10): # iteración de 10 veces, del 0 al 9. Comentarios en el codigo y Funcionalidad extra del codigo , generado por el IDE.
    print(i)
    if i % 2 == 0:
        print("-> Es par")
    else:
        print("-> Es impar")

#"¿Cómo abro un fichero en Python y leo su contenido?"
#Para abrir un fichero en Python y leer su contenido, puedes seguir estos pasos usando la función integrada open. Aquí tienes un ejemplo sencillo:
# Abrir el archivo en modo lectura ("r")
#with open('nombre_del_archivo.txt', 'r', encoding='utf-8') as archivo:    
#contenido = archivo.read()  
# Lee todo el contenido del archivoprint(contenido)
#Explicación:
#La función open recibe dos argumentos principales: el nombre del archivo y el modo. "r" significa "leer".
#El bloque with asegura que el archivo se cierre correctamente después de ser usado.
#La función read() lee todo el contenido del archivo como una sola cadena.
#Puedes cambiar 'nombre_del_archivo.txt' por la ruta de tu archivo.

with open('archivo.txt', 'r', encoding='utf-8') as archivo:
  contenido = archivo.read()
print(contenido) #imprime el contenido del archivo.