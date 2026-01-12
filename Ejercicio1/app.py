from flask import Flask, request, redirect, render_template

app = Flask(__name__)

# Lista global de tareas y contador de ID
tareas = []
siguiente_id = 1


def agregar_tarea(texto):
    """Agrega una nueva tarea a la lista"""
    global siguiente_id
    tareas.append({'id': siguiente_id, 'texto': texto, 'hecho': False})
    siguiente_id += 1


def completar_tarea(id):
    """Marca una tarea como completada"""
    for tarea in tareas:
        if tarea['id'] == id:
            tarea['hecho'] = True
            break


@app.route('/')
def index():
    """Página principal: muestra la lista de tareas"""
    # Ordenar tareas: incompletas primero, luego completadas
    tareas_ordenadas = sorted(tareas, key=lambda t: t['hecho'])
    return render_template('index.html', tareas=tareas_ordenadas)


@app.route('/agregar', methods=['POST'])
def agregar():
    """Procesa el formulario para agregar una nueva tarea"""
    texto_tarea = request.form.get('texto_tarea')
    if texto_tarea:
        agregar_tarea(texto_tarea)
    return redirect('/')


@app.route('/completar/<int:id>')
def completar(id):
    """Marca una tarea como completada"""
    completar_tarea(id)
    return redirect('/')


if __name__ == '__main__':
    app.run(debug=True)
