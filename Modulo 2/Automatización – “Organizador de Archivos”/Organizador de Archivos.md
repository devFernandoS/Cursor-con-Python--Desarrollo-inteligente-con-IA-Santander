# 📂 Automatización – Organizador de Archivos

## Descripción
La automatización de tareas repetitivas es uno de los usos clásicos de la programación. En este ejemplo crearemos un script que organiza archivos en una carpeta, distribuyéndolos en subcarpetas según su tipo.

Ejemplo: en la carpeta "Descargas" tenemos una mezcla de imágenes, PDF, vídeos, etc. El objetivo es que el script cree subdirectorios como **Imagenes, Documentos, Videos, Musica, Otros** y mueva cada archivo al correspondiente según su extensión. El script puede ejecutarse manualmente o programarse para correr cada cierto tiempo.

---

## 🚦 Pasos de desarrollo

### 1️⃣ Entendiendo el problema y planificando
- Definir categorías de extensiones (ejemplo: imágenes = `[.png, .jpg, .gif]`, documentos = `[.pdf, .docx, .txt]`...)
- Listar todos los archivos de la carpeta objetivo.
- Determinar extensión de cada archivo y su categoría.
- Crear la carpeta de la categoría si no existe.
- Mover el archivo a su subcarpeta

*Pregunta frecuente:* ¿Cómo obtengo la extensión de un archivo en Python?
> Usaremos `pathlib.Path.suffix` para manejar extensiones de forma moderna.

---

### 2️⃣ Configurar entorno y archivos
Este proyecto no requiere librerías externas (solo la estándar). Solo crea `organizar.py`.

Por defecto, actuará sobre la carpeta Descargas del usuario, que se puede obtener así:

```python
from pathlib import Path
carpeta_objetivo = Path.home() / "Downloads"
```
---

### 3️⃣ Definir categorías de extensiones
Utiliza un diccionario para agrupar por categoría:

```python
categorias = {
    "Imagenes": [".png", ".jpg", ".jpeg", ".gif"],
    "Documentos": [".pdf", ".docx", ".txt", ".xlsx"],
    "Videos": [".mp4", ".avi", ".mkv"],
    "Musica": [".mp3", ".wav"],
}
categorias_predeterminadas = ["Otros"]
```
Para mapear de extensión a carpeta destino:

```python
extension_a_categoria = {}
for categoria, exts in categorias.items():
    for ext in exts:
        extension_a_categoria[ext.lower()] = categoria
```

---

### 4️⃣ Listar archivos y moverlos

```python
archivos = [f for f in carpeta_objetivo.iterdir() if f.is_file()]
for archivo in archivos:
    ext = archivo.suffix.lower()
    categoria = extension_a_categoria.get(ext, "Otros")
    destino_dir = carpeta_objetivo / categoria
    destino_dir.mkdir(exist_ok=True)
    archivo.rename(destino_dir / archivo.name)
    print(f"Movido {archivo.name} a {categoria}/")
```

---

### 5️⃣ Consideraciones adicionales
- Excluye el propio script: si el organizador está en la carpeta objetivo añade `if archivo.name != "organizar.py": ...`
- Si se ejecuta dos veces seguidas, la segunda vez debería no mover nada (todos ya estarán ordenados).
- Cuidado con archivos duplicados: para robustez, podrías comprobar si el destino existe y añadir un sufijo si es así.

---

## 🧪 Prueba y validación
1. Crea en la carpeta objetivo archivos de prueba: `foto1.jpg`, `documento.txt`, `video.mkv`, `audio.mp3`, `script.py`...
2. Ejecuta `python organizar.py`. Debería crear carpetas y mover los archivos.
3. Revisa la consola y la carpeta para confirmar el ordenamiento.
4. Recuerda probar primero en una carpeta de prueba para evitar problemas accidentales con datos importantes.

---

## ⭐ Mejoras posibles
- Hacerlo recursivo (organizar subcarpetas).
- Añadir argumentos de línea de comandos con `argparse` para mayor flexibilidad.
- Notificaciones al usuario tras finalizar.
- Empaquetado en .exe y ejecución programada con el sistema operativo.
- Modo "deshacer" (para practicar, no es muy útil en la vida real).

---

Con este ejemplo, ves cómo Python puede interactuar con el sistema de archivos con pocas líneas y cómo puedes adaptarlo a tus necesidades futuras.
