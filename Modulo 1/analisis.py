#URL de dataset
# Spotify  "wardabilal/spotify-global-music-dataset-20092025",
import pandas as pd
import matplotlib.pyplot as plt

# Lee el archivo CSV (por ejemplo, 'datos.csv') que debe tener al menos dos columnas numéricas
archivo = 'Modulo 1\spotify_data clean.csv'
df = pd.read_csv(archivo)

print("Primeras filas del dataset:")
print(df.head())

# Suponemos que las columnas se llaman 'col1' y 'col2'.
# Puedes cambiarlas según tu CSV.
col1 = 'track_popularity'
col2 = 'artist_followers'
#print(f"\nAnálisis de la columna '{col2}':")
#print(f"Media: {df[col2].mean()}")
#print(f"Mediana: {df[col2].median()}")
#print(f"Desviación estándar: {df[col2].std()}")

print(f"\nAnálisis de la columna '{col2}':")
print(f"Media: {df[col2].mean()}")
print(f"Mediana: {df[col2].median()}")
print(f"Desviación estándar: {df[col2].std()}")

# Scatter plot: columna 1 vs columna 2
plt.scatter(df[col1], df[col2])
plt.xlabel(col1)
plt.ylabel(col2)
plt.title(f"Scatter plot de {col1} vs {col2}")
plt.grid(True)
plt.show()
# Si quieres cargar el dataset directamente desde Kaggle con pandas:
# 1. Debes tener instalado 'kaggle' (pip install kaggle) y colocar tu kaggle.json en ~/.kaggle/
# 2. Descarga el CSV usando el API de Kaggle (una sola vez es suficiente):

# import os
# os.system("kaggle datasets download -d wardabilal/spotify-global-music-dataset-20092025")
# os.system("unzip spotify-global-music-dataset-20092025.zip")

# Alternativamente, si quieres el enlace directo a la página:
#print("Dataset URL: https://www.kaggle.com/datasets/wardabilal/spotify-global-music-dataset-20092025")

# Una vez descargado, puedes actualizar la variable 'archivo' con el path real del CSV del dataset dentro del .zip.
