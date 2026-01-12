# Editor de Notas - Instrucciones de Uso

## Descripción

Una aplicación de bloc de notas con interfaz gráfica desarrollada con Python y Tkinter. Permite crear, abrir, editar y guardar archivos de texto con una interfaz intuitiva y atajos de teclado.

## Características

- ✅ **Interfaz gráfica moderna** con menús desplegables
- ✅ **Crear, abrir y guardar archivos** de texto
- ✅ **Deshacer/Rehacer** acciones ilimitadas
- ✅ **Cortar, copiar y pegar** texto
- ✅ **Atajos de teclado** para todas las funciones principales
- ✅ **Ajuste de tamaño de fuente** (zoom in/out)
- ✅ **Barra de estado** con información
- ✅ **Scrollbar** para archivos largos
- ✅ **Detección de cambios** y confirmación antes de cerrar
- ✅ **Soporte UTF-8** para caracteres especiales

## Requisitos

- Python 3.6 o superior
- Tkinter (incluido por defecto con Python)

## Instalación

No requiere instalación de librerías externas. Tkinter viene incluido con Python.

## Uso

### Ejecutar la aplicación

```bash
python notas.py
```

Se abrirá una ventana con el editor de notas listo para usar.

## Funciones del Menú

### Menú Archivo

| Función | Descripción | Atajo |
|---------|-------------|-------|
| **Nuevo** | Crea un nuevo archivo en blanco | `Ctrl+N` |
| **Abrir...** | Abre un archivo existente | `Ctrl+O` |
| **Guardar** | Guarda el archivo actual | `Ctrl+S` |
| **Guardar como...** | Guarda con un nuevo nombre | `Ctrl+Shift+S` |
| **Salir** | Cierra la aplicación | `Alt+F4` |

### Menú Edición

| Función | Descripción | Atajo |
|---------|-------------|-------|
| **Deshacer** | Deshace la última acción | `Ctrl+Z` |
| **Rehacer** | Rehace la última acción deshecha | `Ctrl+Y` |
| **Cortar** | Corta el texto seleccionado | `Ctrl+X` |
| **Copiar** | Copia el texto seleccionado | `Ctrl+C` |
| **Pegar** | Pega el texto del portapapeles | `Ctrl+V` |
| **Seleccionar todo** | Selecciona todo el texto | `Ctrl+A` |

### Menú Formato

| Función | Descripción | Atajo |
|---------|-------------|-------|
| **Aumentar fuente** | Aumenta el tamaño de la letra | `Ctrl++` |
| **Disminuir fuente** | Disminuye el tamaño de la letra | `Ctrl+-` |
| **Fuente predeterminada** | Restaura tamaño original | `Ctrl+0` |

### Menú Ayuda

| Función | Descripción |
|---------|-------------|
| **Acerca de** | Información sobre la aplicación |

## Atajos de Teclado

### Gestión de Archivos
- `Ctrl+N` - Nuevo archivo
- `Ctrl+O` - Abrir archivo
- `Ctrl+S` - Guardar
- `Ctrl+Shift+S` - Guardar como
- `Alt+F4` - Salir

### Edición
- `Ctrl+Z` - Deshacer
- `Ctrl+Y` - Rehacer
- `Ctrl+X` - Cortar
- `Ctrl+C` - Copiar
- `Ctrl+V` - Pegar
- `Ctrl+A` - Seleccionar todo

### Formato
- `Ctrl++` - Aumentar fuente
- `Ctrl+-` - Disminuir fuente
- `Ctrl+0` - Fuente predeterminada

## Guía de Uso Paso a Paso

### 1. Crear un Nuevo Documento

1. Ejecuta `python notas.py`
2. La aplicación se abre con un documento en blanco
3. Comienza a escribir inmediatamente

### 2. Guardar tu Trabajo

**Primera vez:**
1. Presiona `Ctrl+S` o ve a `Archivo > Guardar`
2. Se abrirá un diálogo para elegir ubicación y nombre
3. Elige el tipo de archivo (`.txt`, `.py`, `.md`, etc.)
4. Haz clic en "Guardar"

**Guardados posteriores:**
1. Presiona `Ctrl+S` y se guardará automáticamente
2. O usa `Ctrl+Shift+S` para "Guardar como" con nuevo nombre

### 3. Abrir un Archivo Existente

1. Presiona `Ctrl+O` o ve a `Archivo > Abrir`
2. Navega hasta el archivo deseado
3. Selecciona el archivo y haz clic en "Abrir"
4. El contenido se cargará en el editor

### 4. Editar Texto

**Seleccionar texto:**
- Haz clic y arrastra con el ratón
- O usa `Ctrl+A` para seleccionar todo

**Cortar, copiar y pegar:**
- Selecciona el texto deseado
- Usa `Ctrl+X` para cortar, `Ctrl+C` para copiar
- Posiciona el cursor donde quieres pegar
- Usa `Ctrl+V` para pegar

**Deshacer y rehacer:**
- `Ctrl+Z` para deshacer cambios
- `Ctrl+Y` para rehacer lo deshecho

### 5. Ajustar la Fuente

- `Ctrl++` para aumentar el tamaño (útil para presentaciones)
- `Ctrl+-` para disminuir
- `Ctrl+0` para volver al tamaño predeterminado (11pt)

### 6. Cerrar la Aplicación

**Si no hay cambios sin guardar:**
- Haz clic en la X de la ventana
- O usa `Archivo > Salir`

**Si hay cambios sin guardar:**
- La aplicación preguntará si deseas guardar
- Opciones: "Sí" (guardar), "No" (descartar), "Cancelar" (continuar editando)

## Características Avanzadas

### Detección de Cambios

- El título de la ventana muestra `*` si hay cambios sin guardar
- Ejemplo: `*Sin título - Editor de Notas`
- Después de guardar, el `*` desaparece

### Barra de Estado

La barra inferior muestra información útil:
- Estado de las operaciones ("Archivo guardado", "Archivo abierto", etc.)
- Cambios de tamaño de fuente
- Mensajes de estado general

### Tipos de Archivo Soportados

El editor puede trabajar con cualquier archivo de texto:
- `.txt` - Archivos de texto plano
- `.py` - Scripts de Python
- `.md` - Archivos Markdown
- `.html`, `.css`, `.js` - Archivos web
- `.json`, `.xml` - Archivos de datos
- Cualquier otro archivo de texto

**Nota:** No soporta archivos binarios (imágenes, ejecutables, etc.)

### Codificación

- Todos los archivos se guardan en **UTF-8**
- Soporta caracteres especiales: ñ, á, é, í, ó, ú, ü
- Compatible con emojis: 😊 ✨ 🚀

## Estructura del Proyecto

```
Ejercicio4/
├── notas.py              # Aplicación principal
├── .gitignore
├── Readme.md             # Descripción del ejercicio
├── INSTRUCCIONES.md      # Este archivo
└── pruebas/              # Carpeta para archivos de prueba
    ├── ejemplo1.txt
    ├── ejemplo2.py
    └── ejemplo3.md
```

## Ejemplos de Uso

### Ejemplo 1: Tomar Notas Rápidas

```bash
python notas.py
# Escribe tus notas
# Ctrl+S para guardar como "notas_reunión.txt"
```

### Ejemplo 2: Editar Script de Python

```bash
python notas.py
# Ctrl+O para abrir "mi_script.py"
# Edita el código
# Ctrl+S para guardar cambios
```

### Ejemplo 3: Crear Lista de Tareas

```bash
python notas.py
# Escribe:
# - Comprar leche
# - Llamar al médico
# - Terminar proyecto
# Ctrl+S para guardar como "tareas.txt"
```

## Solución de Problemas

### La aplicación no se abre

**Problema:** Error al ejecutar `python notas.py`

**Soluciones:**
1. Verifica que Python esté instalado: `python --version`
2. Verifica que Tkinter esté disponible:
   ```python
   python -m tkinter
   ```
3. Si Tkinter no está instalado (raro), reinstala Python con la opción "tcl/tk"

### Error al abrir archivos

**Problema:** "El archivo no puede ser decodificado como UTF-8"

**Causa:** El archivo está en otra codificación o es binario

**Solución:** Solo abre archivos de texto plano (no Word, PDF, imágenes, etc.)

### Los atajos no funcionan

**Problema:** Los atajos de teclado no responden

**Causa:** Conflicto con el sistema operativo o teclado

**Solución:** Usa los menús desplegables como alternativa

### La ventana es muy pequeña/grande

**Solución:** Arrastra las esquinas de la ventana para redimensionar

## Mejoras Futuras Posibles

### Nivel Básico
- [ ] Buscar y reemplazar texto
- [ ] Contador de palabras/caracteres
- [ ] Numeración de líneas
- [ ] Temas de color (oscuro/claro)

### Nivel Intermedio
- [ ] Múltiples pestañas para varios archivos
- [ ] Resaltado de sintaxis para código
- [ ] Auto-guardado cada X minutos
- [ ] Historial de archivos recientes

### Nivel Avanzado
- [ ] Integración con Git
- [ ] Corrector ortográfico
- [ ] Auto-completado de código
- [ ] Compilar/ejecutar código Python directamente

## Código de Ejemplo para Extensiones

### Añadir Contador de Palabras

```python
def contar_palabras(self):
    contenido = self.text_area.get(1.0, tk.END)
    palabras = len(contenido.split())
    caracteres = len(contenido) - 1  # -1 para el \n extra
    messagebox.showinfo(
        "Estadisticas",
        f"Palabras: {palabras}\nCaracteres: {caracteres}"
    )
```

Agregar al menú:
```python
menu_edicion.add_command(
    label="Contar palabras",
    command=self.contar_palabras
)
```

### Añadir Buscar Texto

```python
def buscar(self):
    ventana_buscar = tk.Toplevel(self)
    ventana_buscar.title("Buscar")

    tk.Label(ventana_buscar, text="Buscar:").pack(pady=5)
    entrada = tk.Entry(ventana_buscar, width=30)
    entrada.pack(pady=5)

    def encontrar():
        texto_buscar = entrada.get()
        contenido = self.text_area.get(1.0, tk.END)
        inicio = contenido.find(texto_buscar)
        if inicio != -1:
            fin = f"1.0+{inicio + len(texto_buscar)}c"
            self.text_area.tag_add("sel", f"1.0+{inicio}c", fin)

    tk.Button(ventana_buscar, text="Buscar", command=encontrar).pack(pady=5)
```

## Recursos Adicionales

- [Documentación de Tkinter](https://docs.python.org/3/library/tkinter.html)
- [Tutorial de Tkinter en español](https://www.python-course.eu/tkinter_text_widget.php)
- [Referencia de widgets](https://tkdocs.com/)

## Licencia

Este proyecto es parte de un ejercicio educativo y está disponible para uso libre.

---

**¡Disfruta creando y editando tus textos!** ✍️📝
