"""
Script que permite:
- Leer un archivo de texto y analizar la frecuencia de palabras,
  mostrando el total, únicas y las más comunes.
- Ofrece una función reutilizable 'contar_palabras' 
  para sumar palabras en cualquier cadena.
- Demuestra por qué usar expresiones regulares da mejores resultados
  que el método split() para estadísticas de texto.
- Incluye tests automáticos y puede ser importado sin ejecutar código
  interactivo gracias a la protección 'if __name__ == \"__main__\"'
"""


# 1. Pedir al usuario la ruta de un archivo de texto.
# 2. Leer el contenido del archivo.
# 3. Separar en palabras.
# 4. Contar número total de palabras.
# 5. (Opcional) Mostrar las 10 palabras más frecuentes y su conteo.

from collections import Counter
import re

def leer_palabras_archivo():
    rutaArchivo=input("Ingrese la ruta del archivo del texto: ")
    try:
        with open(rutaArchivo,"r",encoding="utf-8") as f:
            texto=f.read()
    except FileNotFoundError:
        print("El archivo no existe")
        exit(1)    

    #Separar el contenido en palabras
    palabras = texto.split()
    total_palabras = len(palabras)
    print(f"Total de palabras/simbolos encontradas: {total_palabras}")

    palabrasFind = re.findall(r"\w+", texto.lower())
    print(f"Total palabras: {len(palabrasFind)}")
    palabras_unicas = len(set(palabrasFind))
    print(f"Total de palabras únicas: {palabras_unicas}")

    contador = Counter(palabrasFind)

    mas_comunes = contador.most_common(10)
    print("Palabras más frecuentes:")

    for palabras, freq in mas_comunes:
        print(f"{palabras}: {freq}")

#¿Por qué usar una expresión regular (re.findall) en vez de split() para contar palabras?
#El método split() solo separa el texto en fragmentos usando los espacios en blanco. 
# Esto significa que considera cada elemento entre espacios como una “palabra”. 
# Sin embargo, eso incluye símbolos, signos de puntuación, números pegados a palabras, o palabras con comas y puntos (“Python,”, “útil,”, “C++;”). 
# Así, el conteo es inexacto y normalmente mayor al real.
#En cambio, re.findall(r"\w+", texto.lower()) con el módulo re busca solo secuencias de caracteres alfanuméricos (letras y números), 
# ignorando automáticamente cualquier signo de puntuación y diferenciando menos por escritura o mayúsculas/minúsculas. 
# Esto permite un conteo más preciso de palabras reales, especialmente útil para análisis de frecuencia y comprensión más fiel del texto.
#En resumen:
#split() = cuenta todo separado por espacios (aunque sea un símbolo o palabra incompleta).
#re.findall(r"\w+", texto.lower()) = cuenta las palabras reales del texto, ignorando signos y mayúsculas/minúsculas.
#Por eso, para estadísticas serias de texto, se recomienda siempre el uso de expresiones regulares.    

#Funcion simple que ejecuta funcionalida de test
def contar_palabras(texto):
    palabras = re.findall(r"\w+", texto.lower())
    return len(palabras)

# Test de la función contar_palabras
if __name__ == "__main__": ##Evita que el test ejecute el script con contenido no protejido popr ejecucion de archivos on demanda
    texto_test = "¡Hola! Esto es una prueba, prueba de contar palabras."
    assert contar_palabras(texto_test) == 9, f"Se esperaban 9 palabras pero se obtuvo {contar_palabras(texto_test)}"
    print("Test contar_palabras superado.") 
    print("----")    
    leer_palabras_archivo()