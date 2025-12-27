# Ejercicios de Programación

---

## Ejercicio A: Calculadora Simple

Crea un programa `calculadora.py` que:
- Pida al usuario una **operación** (suma, resta, multiplicación, división) y **dos números**.
- Ejecute la operación y muestre el resultado.
- Repita este ciclo hasta que el usuario escriba "salir" como operación.

---

## Ejercicio B: FizzBuzz

**FizzBuzz** es un clásico:

- Recorre los números del **1 al 50**.
- Si el número es múltiplo de 3, imprime _"Fizz"_.
- Si es múltiplo de 5, imprime _"Buzz"_.
- Si es múltiplo de ambos, imprime _"FizzBuzz"_.
- En otro caso, imprime el número.

Sugerencias:
- Hazlo en Cursor. Escribe solo el esqueleto del `for i in range(1, 51):` y deja que la IA sugiera el resto.
- Verifica que la salida sea correcta. Si detectas errores, corrígelos manualmente o solicita a la IA: _"Corrige el código según las reglas especificadas"_.

---

## Ejercicio C: Análisis de Datos Básico

¿Te animas a hacer un pequeño análisis de datos?

1. Consigue un pequeño conjunto de datos, por ejemplo un **CSV** con dos columnas de números (puedes crearlo manualmente).
2. Escribe un script `analisis.py` que lea el CSV (puedes usar pandas, Cursor te ayudará con las importaciones y el uso).
3. Calcula estadísticas simples de cada columna:
   - Media
   - Mediana
   - Desviación estándar
4. Genera una gráfica de dispersión (_scatter plot_) de una columna vs. la otra. Puedes usar Matplotlib:
   - Pídele a Cursor: _"Traza un scatter plot de col1 vs. col2"_

Observaciones:
- La IA puede generar el código necesario de Matplotlib para ti.
- Ejecuta el script; si estás en Cursor, la gráfica debería abrirse en una ventana externa (o en el panel de plot de VS Code si está habilitado).
- Este ejercicio mezcla programación con un toque de data science y muestra la versatilidad de Cursor.

---