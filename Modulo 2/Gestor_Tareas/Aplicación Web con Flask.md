Aplicación Web con Flask – “Gestor de Tareas Personal”

Descripción: Desarrollaremos una pequeña aplicación web para gestionar tareas pendientes (to-do list). Los usuarios podrán agregar tareas, marcarlas como completadas y ver la lista actual. Usaremos Flask, un micro-framework web de Python muy popular y sencillo de aprender. Este proyecto cubrirá conceptos de desarrollo web como rutas, plantillas HTML, formularios y despliegue local


Crea una carpeta gestor_tareas y ábrela en Cursor. Dentro, crea un entorno virtual e instala Flask:

cd "gestor_tareas" || mkdir "gestor_tareas" && cd "gestor_tareas" && python -m venv venv

pip install flask
Deja que Cursor te ayude creando un archivo principal app.py. Podemos pedir: "Crea un esqueleto de aplicación Flask simple". La IA probablemente generará:

from flask import Flask

app = Flask(__name__)




@app.route('/')

def index():

    return "Hola, mundo!"




if __name__ == '__main__':

    app.run(debug=True)
Esta estructura mínima sirve para comprobar que Flask está funcionando (devolverá "Hola, mundo!" en la página principal).


Ejecución y prueba inicial
Inicia la app desde Cursor. Puedes usar la terminal:
python app.py
Flask por defecto escuchará en http://127.0.0.1:5000. Abre tu navegador en esa URL y verifica que ves el mensaje. (La IA incluso podría recordarte la URL en su respuesta.)

Implementar funcionalidades
Ahora planifiquemos las rutas:

Página principal (/): mostrar la lista de tareas y un formulario para añadir una nueva.

Acción /agregar: procesar el formulario de nueva tarea (por método POST) y luego redirigir a /.

Acción /completar/<id>: marcar una tarea como completada (quizá indicando por URL o formulario qué tarea). Para manejar datos sin base de datos en este simple proyecto, podemos mantener una lista en memoria de tareas. Cada tarea puede ser un diccionario con {'id': ..., 'texto': ..., 'hecho': ...}.

Prueba completa de la app
Reinicia app.py (Flask con debug recarga solo al guardar normalmente, pero a veces es mejor parar y ejecutar de nuevo). Entra a http://127.0.0.1:5000:

Deberías ver “Gestor de Tareas” y una lista (vacía al inicio) y el formulario.
Agrega una tarea "Comprar leche", pulsa agregar. Debe volver a / y mostrar "Comprar leche [Completar]".
Pulsa [Completar], debe tachar "Comprar leche".
Añade varias tareas, comprueba que las no completadas salen sin tachar arriba, etc.
Si algo falla (error 500 en Flask), revisa la consola donde corre la app para ver la traza y corrígelo. La IA puede ayudar interpretando la traza.