Descripción: Desarrollaremos una pequeña aplicación web para gestionar tareas pendientes (to-do list). Los usuarios podrán agregar tareas, marcarlas como completadas y ver la lista actual. Usaremos Flask, un micro-framework web de Python muy popular y sencillo de aprender. Este proyecto cubrirá conceptos de desarrollo web como rutas, plantillas HTML, formularios y despliegue local.

Crea una carpeta gestor_tareas y ábrela en Cursor. Dentro, crea un entorno virtual e instala Flask:

pip install flask
Deja que Cursor te ayude creando un archivo principal app.py. Podemos pedir: "Crea un esqueleto de aplicación Flask simple". La IA probablemente generará:

from flask import Flask

app = Flask(__name__)




@app.route('/')

def index():

    return "Hola, mundo!"




if __name__ == '__main__':

    app.run(debug=True)
Esta estructura mínima sirve para comprobar que Flask está funcionando (devolverá "Hola, mundo!" en la página principal).Crea una carpeta gestor_tareas y ábrela en Cursor. Dentro, crea un entorno virtual e instala Flask:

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

Inicia la app desde Cursor. Puedes usar la terminal:
python app.py
Flask por defecto escuchará en http://127.0.0.1:5000. Abre tu navegador en esa URL y verifica que ves el mensaje. (La IA incluso podría recordarte la URL en su respuesta.)


---
Ahora planifiquemos las rutas:

Página principal (/): mostrar la lista de tareas y un formulario para añadir una nueva.
Acción /agregar: procesar el formulario de nueva tarea (por método POST) y luego redirigir a /.
Acción /completar/<id>: marcar una tarea como completada (quizá indicando por URL o formulario qué tarea). Para manejar datos sin base de datos en este simple proyecto, podemos mantener una lista en memoria de tareas. Cada tarea puede ser un diccionario con {'id': ..., 'texto': ..., 'hecho': ...}.
---
Empezaremos con algo global en app.py:

tareas = []

siguiente_id = 1

Y funciones para agregar y marcar:

def agregar_tarea(texto):

    global siguiente_id

    tareas.append({'id': siguiente_id, 'texto': texto, 'hecho': False})

    siguiente_id += 1




def completar_tarea(id):

    for tarea in tareas:

        if tarea['id'] == id:

            tarea['hecho'] = True

            break
Puedes escribir esto manualmente o describirlo a la IA: "Necesito una lista global de tareas con campo id incremental y funciones agregar_tarea(texto) y completar_tarea(id)". Atención: Manejar datos en variables globales está bien para pruebas, pero si la app se reinicia, se pierden. En un despliegue real usaríamos una BD. Aquí simplificamos.

---
Define la ruta principal para mostrar tareas:

from flask import Flask, request, redirect, render_template

 

# ... app = Flask(__name__), tareas list, etc.

 

@app.route('/')

def index():

    # Ordenar tareas: incompletas primero, luego completadas

    tareas_ordenadas = sorted(tareas, key=lambda t: t['hecho'])

    return render_template('index.html', tareas=tareas_ordenadas)
Ahora la ruta para agregar:

@app.route('/agregar', methods=['POST'])

def agregar():

    texto_tarea = request.form.get('texto_tarea')

    if texto_tarea:

        agregar_tarea(texto_tarea)

    return redirect('/')
Y la ruta para marcar como completada:

@app.route('/completar/<int:id>')

def completar(id):

    completar_tarea(id)

   return redirect('/')
Aquí usamos render_template, así que debemos crear una plantilla HTML.
--
Crea una carpeta templates dentro del proyecto (en la raíz). Dentro, un archivo index.html. Pídele a Cursor: "Genera una plantilla HTML para listar tareas y un formulario para añadir nueva". La IA sabrá que en Flask se usa Jinja2 para iterar:

<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Mis Tareas</title>
</head>
<body>
    <h1>Gestor de Tareas</h1>
    <ul>
        {% for tarea in tareas %}
            <li>
                {% if tarea.hecho %}
                    <s>{{ tarea.texto }}</s>
                {% else %}
                    {{ tarea.texto }} <a href="/completar/{{ tarea.id }}">[Completar]</a>
                {% endif %}
            </li>
        {% endfor %}
    </ul>
    <form action="/agregar" method="post">
        <input type="text" name="texto_tarea" placeholder="Nueva tarea" required>
        <button type="submit">Agregar</button>
    </form>
</body>
</html>
Ajusta la sintaxis Jinja: en lugar de tarea.hecho debe ser tarea['hecho'] ya que es dict (o mejor pasar objetos). Para evitar complicaciones, podemos hacer que la IA cree clases o SimpleNamespace para las tareas, pero mantengamos dict y use la sintaxis tarea['campo'] en la plantilla:

{% if tarea['hecho'] %}

    <s>{{ tarea['texto'] }}</s>

{% else %}

    {{ tarea['texto'] }} <a href="/completar/{{ tarea['id'] }}">[Completar]</a>

{% endif %}
Refinamiento: Quizá querrás estilizar con CSS. Eso es adicional, pero podrías añadir un poco inline o vincular a un CSS externo.

---
Reinicia app.py (Flask con debug recarga solo al guardar normalmente, pero a veces es mejor parar y ejecutar de nuevo). Entra a http://127.0.0.1:5000:

Deberías ver “Gestor de Tareas” y una lista (vacía al inicio) y el formulario.
Agrega una tarea "Comprar leche", pulsa agregar. Debe volver a / y mostrar "Comprar leche [Completar]".
Pulsa [Completar], debe tachar "Comprar leche".
Añade varias tareas, comprueba que las no completadas salen sin tachar arriba, etc.
Si algo falla (error 500 en Flask), revisa la consola donde corre la app para ver la traza y corrígelo. La IA puede ayudar interpretando la traza.