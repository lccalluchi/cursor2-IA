# Organizador de Archivos - Instrucciones de Uso

## Descripción

Script de Python que organiza automáticamente archivos en una carpeta distribuyéndolos en subcarpetas según su tipo/extensión. Ideal para mantener organizadas carpetas como "Descargas", "Documentos", etc.

## Características

- **Organización automática** por tipo de archivo
- **7 categorías predefinidas**: Imágenes, Documentos, Videos, Música, Comprimidos, Ejecutables, Código
- **Modo prueba** para ver qué haría sin mover archivos
- **Manejo de duplicados** renombra automáticamente archivos con el mismo nombre
- **Estadísticas** muestra resumen de archivos organizados
- **Seguro** no mueve el script mismo ni carpetas

## Categorías de Archivos

| Categoría | Extensiones |
|-----------|-------------|
| **Imágenes** | .png, .jpg, .jpeg, .gif, .bmp, .svg, .webp, .ico |
| **Documentos** | .pdf, .docx, .doc, .txt, .xlsx, .xls, .pptx, .ppt, .odt, .ods |
| **Videos** | .mp4, .avi, .mkv, .mov, .wmv, .flv, .webm |
| **Música** | .mp3, .wav, .flac, .aac, .ogg, .wma, .m4a |
| **Comprimidos** | .zip, .rar, .7z, .tar, .gz, .bz2 |
| **Ejecutables** | .exe, .msi, .bat, .sh, .app, .deb, .rpm |
| **Código** | .py, .js, .java, .c, .cpp, .h, .cs, .php, .html, .css, .json, .xml, .sql |
| **Otros** | Cualquier otra extensión no listada |

## Requisitos

- Python 3.6 o superior
- No requiere librerías externas (solo biblioteca estándar)

## Uso

### 1. Modo Prueba (Recomendado para primera vez)

Muestra lo que haría sin mover archivos realmente:

```bash
python organizar.py --prueba
```

### 2. Organizar Carpeta Actual

```bash
python organizar.py
```

### 3. Organizar Carpeta Específica

```bash
python organizar.py -p carpeta_prueba
```

O con ruta completa:

```bash
python organizar.py -p "C:\Users\Usuario\Downloads"
```

### 4. Modo Verbose (Ver Detalles)

```bash
python organizar.py -v
```

### 5. Combinaciones

```bash
# Prueba con detalles en carpeta específica
python organizar.py -p carpeta_prueba --prueba -v
```

## Ejemplos de Uso

### Ejemplo 1: Probar con carpeta de prueba

```bash
cd Ejercicio3
python organizar.py -p carpeta_prueba --prueba
```

Salida esperada:
```
======================================================================
ORGANIZADOR DE ARCHIVOS
======================================================================
Carpeta objetivo: carpeta_prueba
[MODO PRUEBA] No se moveran archivos realmente
======================================================================

[INFO] Se encontraron 15 archivos para organizar

[OK] foto1.jpg -> Imagenes/
[OK] foto2.png -> Imagenes/
[OK] animacion.gif -> Imagenes/
[OK] documento.txt -> Documentos/
[OK] reporte.pdf -> Documentos/
[OK] datos.xlsx -> Documentos/
[OK] video.mp4 -> Videos/
[OK] pelicula.mkv -> Videos/
[OK] cancion.mp3 -> Musica/
[OK] sonido.wav -> Musica/
[OK] archivo.zip -> Comprimidos/
[OK] backup.tar.gz -> Comprimidos/
[OK] script.py -> Codigo/
[OK] index.html -> Codigo/
[OK] notas.txt -> Documentos/

======================================================================
RESUMEN
======================================================================
Archivos procesados: 15/15

Archivos por categoria:
----------------------------------------------------------------------
  Codigo              :   2 archivos
  Comprimidos         :   2 archivos
  Documentos          :   4 archivos
  Imagenes            :   3 archivos
  Musica              :   2 archivos
  Videos              :   2 archivos
======================================================================

[MODO PRUEBA] Ejecuta sin '--prueba' para organizar realmente
```

### Ejemplo 2: Organizar realmente

```bash
python organizar.py -p carpeta_prueba
```

### Ejemplo 3: Organizar Descargas (con cuidado!)

**⚠️ PRECAUCIÓN**: Prueba primero en modo prueba

```bash
# Primero ver qué haría
python organizar.py -p "%USERPROFILE%\Downloads" --prueba

# Si estás satisfecho, ejecutar realmente
python organizar.py -p "%USERPROFILE%\Downloads"
```

## Opciones de Línea de Comandos

```
python organizar.py [-h] [-p PATH] [--prueba] [-v]

Argumentos opcionales:
  -h, --help            Muestra este mensaje de ayuda
  -p PATH, --path PATH  Ruta de la carpeta a organizar (default: carpeta actual)
  --prueba              Modo prueba: muestra lo que haría sin mover archivos
  -v, --verbose         Muestra información detallada de cada archivo movido
```

## Seguridad

### Protecciones Implementadas

1. **No mueve el script mismo** - Excluye automáticamente `organizar.py`
2. **Manejo de duplicados** - Renombra archivos con el mismo nombre añadiendo `_1`, `_2`, etc.
3. **Solo archivos** - Ignora carpetas/subdirectorios
4. **Validación de rutas** - Verifica que la carpeta existe antes de procesar

### Recomendaciones

- **Siempre usa `--prueba` primero** en carpetas importantes
- **Haz backup** de carpetas críticas antes de organizar
- **Prueba en `carpeta_prueba`** incluida en el proyecto
- **No ejecutes en raíz del sistema** (C:\, /, etc.)

## Estructura del Proyecto

```
Ejercicio3/
├── organizar.py           # Script principal
├── carpeta_prueba/        # Carpeta de prueba con archivos de ejemplo
│   ├── foto1.jpg
│   ├── documento.txt
│   ├── video.mp4
│   └── ... (15 archivos de prueba)
├── .gitignore
├── Readme.md              # Descripción original del ejercicio
└── INSTRUCCIONES.md       # Este archivo
```

## Flujo de Trabajo Típico

1. **Prueba primero**
   ```bash
   python organizar.py -p carpeta_a_organizar --prueba
   ```

2. **Revisa la salida** - Verifica que las categorías son correctas

3. **Ejecuta realmente**
   ```bash
   python organizar.py -p carpeta_a_organizar
   ```

4. **Verifica el resultado** - Comprueba que los archivos se movieron correctamente

## Ampliaciones Posibles

### 1. Añadir más categorías

Edita el diccionario `CATEGORIAS` en `organizar.py`:

```python
CATEGORIAS = {
    "Imagenes": [...],
    "MisNuevosArchivos": [".ext1", ".ext2"],  # Nueva categoría
    ...
}
```

### 2. Automatizar con Tarea Programada (Windows)

```bash
# Convertir a ejecutable con PyInstaller
pip install pyinstaller
pyinstaller --onefile organizar.py

# Agregar al Programador de Tareas de Windows
# Ruta: Panel de Control > Herramientas administrativas > Programador de tareas
```

### 3. Notificaciones

Instalar `plyer` para notificaciones:

```bash
pip install plyer
```

Agregar al final del script:

```python
from plyer import notification
notification.notify(
    title='Organizador de Archivos',
    message=f'Se organizaron {archivos_movidos} archivos',
    timeout=10
)
```

### 4. Deshacer cambios

Crear un script `deshacer.py` que mueva archivos de vuelta a la raíz:

```python
# Mover todos los archivos de subcarpetas a la raíz
for subcarpeta in carpeta_objetivo.iterdir():
    if subcarpeta.is_dir():
        for archivo in subcarpeta.iterdir():
            if archivo.is_file():
                archivo.rename(carpeta_objetivo / archivo.name)
        subcarpeta.rmdir()
```

## Solución de Problemas

### Error: "La carpeta no existe"

- Verifica que la ruta es correcta
- Usa comillas si la ruta tiene espacios: `"C:\Mi Carpeta"`

### Error: "Permission denied"

- Algunos archivos pueden estar en uso
- Cierra programas que puedan estar usando los archivos
- Ejecuta como administrador si es necesario

### Los archivos no se mueven

- Verifica que no estés en modo `--prueba`
- Asegúrate de tener permisos de escritura en la carpeta

## Recursos

- [Documentación de pathlib](https://docs.python.org/3/library/pathlib.html)
- [Módulo argparse](https://docs.python.org/3/library/argparse.html)
- [Gestión de archivos en Python](https://realpython.com/working-with-files-in-python/)

---

**¡Mantén tus carpetas organizadas!** 📁✨
