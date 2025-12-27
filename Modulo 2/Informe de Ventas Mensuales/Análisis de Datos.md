# 📈 Análisis de Datos de Ventas Mensuales

## Descripción
Supongamos que disponemos de un archivo CSV con datos de ventas de una tienda, con columnas como “fecha”, “producto”, “cantidad vendida” y “precio”. El objetivo es analizar estos datos para obtener:
- Ventas totales por mes.
- Producto más vendido (en cantidad).
- Producto con mayores ingresos.
- Visualizaciones: gráfico de ventas por mes y gráfico de ventas por producto (top 5).

Usaremos **pandas** para manipulación de datos y **matplotlib** (o seaborn) para gráficas. Este ejercicio refleja tareas comunes de analítica de datos.

---

## 🚦 Pasos de desarrollo

### 1️⃣ Preparar entorno y datos
- Crea un nuevo proyecto llamado `analisis_ventas`.
- Consigue un CSV de muestra. Si no tienes uno, puedes fabricarlo con pandas:

```python
import pandas as pd
import numpy as np
import random

fechas = pd.date_range(start='2025-01-01', periods=90, freq='D')
productos = ['A', 'B', 'C', 'D', 'E']
datos = []
for fecha in fechas:
    for _ in range(random.randint(1, 3)):
        producto = random.choice(productos)
        cantidad = random.randint(1, 5)
        precio = float(random.choice([10, 15, 20, 25, 30]))
        datos.append([fecha, producto, cantidad, precio])
df = pd.DataFrame(datos, columns=['fecha', 'producto', 'cantidad', 'precio'])
df.to_csv('ventas.csv', index=False)
```
---

### 2️⃣ Instalar librerías y crear el script principal
Instala pandas y matplotlib:
```bash
pip install pandas matplotlib
```
Crea un archivo `analisis.py`.

---

### 3️⃣ Planificación del análisis
Organiza tu script con comentarios para cada etapa:
```python
# 1. Cargar datos del CSV
# 2. Calcular ventas totales por mes
# 3. Encontrar producto más vendido y con mayor ingreso
# 4. Graficar ventas por mes
# 5. Graficar top 5 productos por ingresos
```
---

### 4️⃣ Cargar datos y preparación
def cargar_datos():
    import pandas as pd
    df = pd.read_csv('ventas.csv', parse_dates=['fecha'])
    df['cantidad'] = pd.to_numeric(df['cantidad'])
    df['precio'] = pd.to_numeric(df['precio'])
    return df

df = cargar_datos()

---

### 5️⃣ Ventas totales por mes

```python
df['mes'] = df['fecha'].dt.to_period('M')
ventas_por_mes = df.groupby('mes').apply(lambda d: (d['cantidad'] * d['precio']).sum())
ventas_por_mes = ventas_por_mes.sort_index()
print("Ventas por mes:")
print(ventas_por_mes)
```

---

### 6️⃣ Producto más vendido y con mayor ingreso

```python
df['ingreso'] = df['cantidad'] * df['precio']
ventas_prod = df.groupby('producto').agg({'cantidad': 'sum', 'ingreso': 'sum'})
mas_vendido = ventas_prod['cantidad'].idxmax()
mayor_ingreso = ventas_prod['ingreso'].idxmax()
print(f"Producto más vendido: {mas_vendido} (total {ventas_prod.loc[mas_vendido, 'cantidad']})")
print(f"Producto con mayores ingresos: {mayor_ingreso} (total {ventas_prod.loc[mayor_ingreso, 'ingreso']:.2f} €)")
```

---

### 7️⃣ Graficar ventas por mes
```python
import matplotlib.pyplot as plt
ventas_por_mes.index = ventas_por_mes.index.astype(str)
plt.figure(figsize=(6,4))
ventas_por_mes.plot(kind='bar')
plt.title("Ventas por Mes")
plt.xlabel("Mes")
plt.ylabel("Ventas (€)")
plt.tight_layout()
plt.savefig("ventas_por_mes.png")
plt.show()
```

---

### 8️⃣ Gráfico top 5 productos por ingreso
```python
top5 = ventas_prod.nlargest(5, 'ingreso')
plt.figure(figsize=(6,4))
plt.bar(top5.index, top5['ingreso'])
plt.title("Top 5 Productos por Ingresos")
plt.ylabel("Ingresos (€)")
plt.xlabel("Producto")
plt.tight_layout()
plt.savefig("top5_productos.png")
plt.show()
```
---

### 9️⃣ Ejecución y análisis de resultados
Ejecuta el script:
```bash
python analisis.py
```
Se imprimirá la tabla de ventas por mes, el producto más vendido y el top con mayor ingreso, y podrás ver los gráficos generados.

---

## 💡 Consejos y extensión
- Ajusta los datos si quieres ver otros patrones curiosos (mayores ventas en cierto mes, productos premium que generan mucho ingreso, etc).
- Puedes generar un informe en HTML o TXT con las tablas y las rutas a las imágenes.
- Si tienes muchos datos diarios, prueba técnicas de pronóstico como media móvil usando pandas.
- Intenta migrar este análisis a un Notebook Jupyter para mezclar código, resultados y explicaciones visuales.

---

¿Necesitas más ejemplos visuales, generación de datos sintéticos, informes automáticos o ver cómo guardar las gráficas en carpetas específicas? ¡Consúltamelo!
