# 📝 Aplicación Web con Flask – Gestor de Tareas Personal

## Descripción
Desarrollaremos una pequeña aplicación web para gestionar tareas pendientes (**to-do list**). 
Los usuarios podrán:
- Agregar tareas
- Marcarlas como completadas
- Ver la lista actual

Se usará **Flask**, un micro-framework web de Python muy popular y sencillo de aprender. 
Este proyecto cubre:
- Rutas web
- Plantillas HTML
- Formularios
- Despliegue local

---

## 🏁 Comenzando el proyecto

1. **Crea y abre la carpeta del proyecto:**
   ```bash
   mkdir gestor_tareas && cd gestor_tareas
   ```
2. **Crea un entorno virtual e instala Flask:**
   ```bash
   python -m venv venv
   venv\Scripts\activate     # En Windows
   # source venv/bin/activate   # En Linux/MacOS
   pip install flask
   ```
3. **Crea el archivo principal `app.py`:**

   ```python
   from flask import Flask

   app = Flask(__name__)

   @app.route('/')
   def index():
       return "Hola, mundo!"

   if __name__ == '__main__':
       app.run(debug=True)
   ```

---

## ▶️ Ejecución y prueba inicial

Ejecuta el servidor local:
```bash
python app.py
```
- Abre tu navegador en **http://127.0.0.1:5000**
- Deberías ver el mensaje `"Hola, mundo!"`

---

## 🚦 Estructura de rutas y funcionalidades

- **Página principal `/`**: muestra la lista de tareas y un formulario para agregar nuevas tareas.
- **Ruta `/agregar`**: procesa el formulario (POST), añade una tarea y redirige a `/`.
- **Ruta `/completar/<id>`**: marca una tarea como completada.  
  *(En este proyecto simple, las tareas se guardan en una lista en memoria como diccionarios: `{'id': ..., 'texto': ..., 'hecho': ...}`)*

---

## 🧪 Prueba completa de la app

1. Visualiza “Gestor de Tareas” con la lista (vacía al inicio) y el formulario.
2. Agrega una tarea (ej: “Comprar leche”) y pulsa *Agregar*.
3. Se mostrará con [Completar]. Al hacer clic, debe tacharse la tarea.
4. Añade más tareas y verifica estos estados.
5. Si ocurre un **Error 500**, revisa la consola donde ejecutas la app para la traza.

---

## ⭐ Mejoras opcionales

### ❇️ Eliminar/editar tareas, o guardar tareas en archivo JSON (persistencia):

#### Guardar tareas en JSON
```python
import json

def guardar_datos():
    with open('tareas.json', 'w') as f:
        json.dump({'siguiente_id': siguiente_id, 'tareas': tareas}, f)

# Llamar a guardar_datos() al agregar o completar tarea

def cargar_datos():
    global siguiente_id, tareas
    try:
        with open('tareas.json', 'r') as f:
            data = json.load(f)
            tareas = data['tareas']
            siguiente_id = data['siguiente_id']
    except FileNotFoundError:
        pass
# Llamar cargar_datos() al inicio, antes de definir rutas
```
Ahora, cuando reinicies tu app, las tareas previas se cargarán desde el JSON.

---

> ¿Necesitas ayuda para plantillas HTML, formularios web, o avanzar hacia un CRUD completo? ¡Consúltame!
