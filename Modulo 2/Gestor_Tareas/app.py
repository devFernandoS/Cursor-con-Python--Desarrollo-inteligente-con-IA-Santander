from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "¡Hola, mundo! Esta es una aplicación Flask básica."

if __name__ == "__main__":
    app.run(debug=True)


tareas=[]

siguiente_id = 1 ## Para simular id db, que no inicia en 0.


def agregar_tarea(texto):

    global siguiente_id

    tareas.append({'id': siguiente_id, 'texto': texto, 'hecho': False})

    siguiente_id += 1




def completar_tarea(id):

    for tarea in tareas:

        if tarea['id'] == id:

            tarea['hecho'] = True #Actualiza estado "hecho"

            break   