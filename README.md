# Cursor con Python - Desarrollo inteligente con IA Santander

Repositorio del curso **"Cursor con Python - Desarrollo inteligente con IA Santander"**, desarrollado con el respaldo de **Santander**.

---

## 📚 Descripción

Este repositorio contiene materiales, ejercicios y ejemplos prácticos enfocados en el aprendizaje de **Python** y el desarrollo de soluciones inteligentes utilizando herramientas de Inteligencia Artificial.

El objetivo es brindar una formación integral, desde los conceptos básicos de programación hasta la implementación de proyectos aplicados que resuelven problemas reales mediante IA.

---

## 🗂️ Estructura del repositorio

- **Módulo 1:** Fundamentos de Python, ejercicios iniciales, análisis y manipulación de datos.
  <!-- Puedes agregar más módulos aquí a medida que avance el curso. -->

Cada módulo incluye:
- Scripts de ejemplo
- Archivos de datos
- Ejercicios prácticos

---

## ⚙️ Instalación

1. **Clona el repositorio**  
   ```bash
   git clone https://github.com/devFernandoS/Cursor-con-Python--Desarrollo-inteligente-con-IA-Santander.git
   ```
2. **Accede a la carpeta del proyecto**  
   ```bash
   cd "Cursor con Python -Desarrollo inteligente con IA Santander"
   ```
3. **(Opcional) Crea y activa un entorno virtual**  
   ```bash
   python -m venv venv
   ```
   - En Windows:
     ```bash
     venv\Scripts\activate
     ```
   - En Linux/MacOS:
     ```bash
     source venv/bin/activate
     ```
4. **Instala las dependencias necesarias**  
   ```bash
   pip install -r requirements.txt
   ```

---

## 🚀 Instrucciones de uso

- Puedes ejecutar los diferentes scripts de cada módulo según las instrucciones específicas en los archivos `.md` o en los propios scripts.
- **Ejemplo para ejecutar un script:**  
  ```bash
  python "Modulo 1/analisis.py"
  ```
- Para modificar o probar ejercicios, edita los archivos dentro del módulo correspondiente y ejecútalos desde tu consola o IDE preferido.

### 🔄 Cómo generar un ejecutable (.exe) para contador_palabras

Si quieres crear un ejecutable para Windows a partir de `contador.py` (en `Modulo 1/unidad 3/contador_palabras`), puedes hacerlo así:

1. Instala PyInstaller (una única vez):
   ```bash
   pip install pyinstaller
   ```
2. Desde la terminal, posiciona la ruta del script e instala el ejecutable:
   ```bash
   cd "Modulo 1/unidad 3/contador_palabras"
   pyinstaller --onefile contador.py
   ```
3. El archivo `contador.exe` se generará en la carpeta `dist/` dentro de ese mismo directorio.
   Puedes ejecutarlo haciendo doble clic sobre él o desde la terminal.

---

¿Tienes dudas o sugerencias? ¡No dudes en contribuir o abrir un issue!

---

Curso desarrollado en el marco de la iniciativa educativa de **Santander**.
