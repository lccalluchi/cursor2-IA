Descripción: La automatización de tareas repetitivas es uno de los usos clásicos de la programación. En este ejemplo, crearemos un script que organiza archivos en una carpeta, distribuyéndolos en subcarpetas según su tipo. Por ejemplo, en la carpeta de "Descargas" tenemos una mezcla de imágenes, documentos PDF, vídeos, etc. Queremos que el script cree subdirectorios como Imagenes, Documentos, Videos, Otros y mueva cada archivo al correspondiente según su extensión. Este script se puede ejecutar manualmente o programarse para que corra cada cierto tiempo.

Pasos de desarrollo:

Entender el problema y planificar
En pseudocódigo:

- Definir categorías de extensiones (por ejemplo: imágenes = [".png", ".jpg", ".gif"], documentos = [".pdf", ".docx", ".txt"], etc.)
- Listar todos los archivos de la carpeta objetivo.
- Para cada archivo, determinar su extensión y, por tanto, su categoría.
- Crear la carpeta de categoría si no existe.
- Mover el archivo a esa carpeta.
Pregunta a la IA: "¿Cómo obtengo la extensión de un archivo en Python?". Te recordará os.path.splitext o pathlib.Path.suffix. Emplearemos pathlib por ser moderno:

from pathlib import Path
Configurar entorno
Este proyecto no requiere libs externas (solo la estándar), así que simplemente inicia un script organizar.py. Quizá quieras que por defecto actúe sobre la carpeta Descargas del usuario. Puedes obtener el directorio de Descargas en diferentes OS; para simplicidad, indícalo manualmente o usa Path.home() / "Downloads".

import os

from pathlib import Path

 

carpeta_objetivo = Path.home() / "Downloads"
(Si estás probando, quizás crea una carpeta de prueba con archivos ficticios para no desordenar tu Descargas real).

Definir categorías de extensiones
Podemos usar un diccionario donde las claves sean nombres de carpeta destino y los valores listas de extensiones:

categorias = {

    "Imagenes": [".png", ".jpg", ".jpeg", ".gif"],

    "Documentos": [".pdf", ".docx", ".txt", ".xlsx"],

    "Videos": [".mp4", ".avi", ".mkv"],

    "Musica": [".mp3", ".wav"],

}

categorias_predeterminadas = ["Otros"]  # donde irá lo que no encaje en las anteriores
Podríamos hacer que si un archivo coincide con varias (no debería si definimos bien extensiones exclusivas) o con ninguna, vaya a "Otros". La IA puede sugerir un enfoque distinto: por ejemplo, invertir el dict para mapear extensión->carpeta, lo cual simplifica la búsqueda. Podríamos generar un dict:

extension_a_categoria = {}

for categoria, exts in categorias.items():

    for ext in exts:

        extension_a_categoria[ext.lower()] = categoria
Así luego simplemente vemos extension_a_categoria.get(ext, "Otros").

Listar archivos y filtrar
archivos = [f for f in carpeta_objetivo.iterdir() if f.is_file()]

iterdir() lista contenidos; nos quedamos con files (no directorios). Recorremos:

for archivo in archivos:

    ext = archivo.suffix.lower()

    categoria = extension_a_categoria.get(ext, "Otros")

    destino_dir = carpeta_objetivo / categoria

    destino_dir.mkdir(exist_ok=True)

    archivo.rename(destino_dir / archivo.name)

    print(f"Movido {archivo.name} a {categoria}/")
Explicación: archivo.suffix da la extensión (con punto). Buscamos en nuestro mapa, si no está cae a "Otros". Creamos la carpeta si no existe (mkdir(exist_ok=True) no falla si ya está). Luego usamos Path.rename que mueve el archivo a la nueva ruta (equivalente a un mv/rename OS). Finalmente imprimimos lo hecho.

Consideración: Esto moverá todos los archivos, incluyendo quizá el script mismo si estuviera dentro de Descargas. Podemos excluirlo añadiendo una condición de que archivo.name != "organizar.py" por seguridad.
También, si ejecutas 2 veces seguidas, la segunda vez no encontrará nada en Descargas (ya que todo se movió). Podrías modificar para que busque recursivamente en subcarpetas "Otros"? Pero suponemos que solo se aplica a la raíz de Descargas.
Cuidado con colisiones: si hay dos archivos con mismo nombre en categorías distintas, rename puede sobreescribir. Para robustez, podrías comprobar si el destino existe y en ese caso renombrar añadiendo sufijo. Para no extender demasiado, asumiremos no hay duplicados.
Ejecutar y comprobar
Prueba el script con algunos archivos de ejemplo:

Crea en la carpeta objetivo archivos: "foto1.jpg", "documento.txt", "video.mkv", "audio.mp3", "script.py".
Ejecuta python organizar.py. Debería crear subfolders: Imagenes (con foto1.jpg), Documentos (con documento.txt), Videos (con video.mkv), Musica (con audio.mp3), Otros (quizá con script.py si no lo contemplamos en doc).
Verifica los print en consola indicando los movimientos.
Revisa la carpeta para confirmar.
Si reincides, comprueba que no rompa (debería ignorar carpetas, porque filtramos f.is_file; los archivos ya movidos no estarán en la lista).
Mejoras y posibilidades
Este script sencillo puede ampliarse:

Hacerlo recursivo: que también organice en subdirectorios? (cuidado, podría mover cosas ya organizadas).
Añadir interfaz: Por ejemplo, con argparse permitir elegir la carpeta objetivo desde la línea de comandos, o seleccionar si sobreescribir archivos duplicados o no.
Integrar con el sistema: En Windows, podrías convertirlo a .exe con PyInstaller y programarlo en el registro de tareas. En mac/Linux, añadirlo a cron. Esto ya es fuera de Python en sí, pero el script está listo.
Notificaciones: Podrías hacer que envíe una notificación al terminar. En Windows, quizás usar plyer para notificaciones, en mac usar terminal-notifier vía os.system, etc. La IA puede darte recetas según el OS.
Revertir acción: tal vez un modo "deshacer" que junte todo de vuelta (educativo, para practicar, no muy útil en la vida real).
Seguridad
Ten cuidado al probar en carpetas reales con archivos importantes; aunque el script es simple, un bug podría mover cosas inesperadamente. Probar en entorno controlado primero.

 

Con este ejemplo, vemos cómo Python puede interactuar con el sistema de archivos de manera poderosa con pocas líneas, y cómo Cursor facilita recordarnos los métodos correctos. Por ejemplo, quizá no recordabas de memoria Path.rename, pero preguntando "¿Cómo muevo un archivo en Python?" o usando la completación (escribiendo archivo.re y viendo sugerencias), obtuviste la respuesta sin consultar documentación externa.