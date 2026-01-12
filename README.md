# Curso Práctico de Python con Cursor AI 🚀

Este repositorio contiene 4 proyectos prácticos de Python desarrollados con la asistencia de **Cursor AI**, demostrando cómo la inteligencia artificial puede acelerar el desarrollo de software y facilitar el aprendizaje de programación.

## 📋 Tabla de Contenidos

- [Descripción General](#descripción-general)
- [Ejercicios Implementados](#ejercicios-implementados)
  - [Ejercicio 1: Gestor de Tareas Web](#ejercicio-1-gestor-de-tareas-web-flask)
  - [Ejercicio 2: Análisis de Datos de Ventas](#ejercicio-2-análisis-de-datos-de-ventas-pandas--matplotlib)
  - [Ejercicio 3: Organizador de Archivos](#ejercicio-3-organizador-de-archivos-automatización)
  - [Ejercicio 4: Editor de Notas GUI](#ejercicio-4-editor-de-notas-gui-tkinter)
- [Tecnologías Utilizadas](#tecnologías-utilizadas)
- [Cómo Usamos Cursor AI](#cómo-usamos-cursor-ai)
- [Requisitos](#requisitos)
- [Estructura del Proyecto](#estructura-del-proyecto)
- [Conclusiones](#conclusiones)

---

## 🎯 Descripción General

Este proyecto es una colección de 4 ejercicios prácticos que cubren diferentes áreas del desarrollo con Python:

1. **Desarrollo Web** - Aplicaciones Flask con templates HTML
2. **Ciencia de Datos** - Análisis y visualización con pandas/matplotlib
3. **Automatización** - Scripts para tareas del sistema operativo
4. **Interfaces Gráficas** - Aplicaciones de escritorio con Tkinter

Cada ejercicio fue desarrollado **completamente con la asistencia de Cursor AI**, demostrando cómo la IA puede:
- Acelerar el desarrollo de código
- Explicar conceptos complejos
- Generar documentación completa
- Crear ejemplos de prueba
- Seguir mejores prácticas

---

## 📚 Ejercicios Implementados

### Ejercicio 1: Gestor de Tareas Web (Flask) 📝

**Descripción:** Aplicación web completa para gestionar tareas pendientes (to-do list) con interfaz HTML.

**Tecnologías:**
- Flask 3.1.2 (framework web)
- HTML/CSS (templates)
- Jinja2 (motor de plantillas)

**Características:**
- ✅ Agregar tareas nuevas
- ✅ Marcar tareas como completadas
- ✅ Visualización organizada (pendientes primero)
- ✅ Interfaz web responsive
- ✅ Servidor de desarrollo Flask

**Archivos principales:**
```
Ejercicio1/
├── app.py              # Aplicación Flask principal
├── templates/
│   └── index.html     # Plantilla HTML
├── requirements.txt    # Dependencias (Flask)
└── iniciar.bat        # Script de inicio rápido
```

**Cómo ejecutar:**
```bash
cd Ejercicio1
iniciar.bat
# O manualmente:
venv\Scripts\activate
python app.py
# Abrir: http://127.0.0.1:5000
```

**Lo que aprendimos:**
- Estructura de una aplicación Flask
- Manejo de rutas y métodos HTTP (GET/POST)
- Renderizado de templates con Jinja2
- Gestión de estado en memoria
- Buenas prácticas en desarrollo web

---

### Ejercicio 2: Análisis de Datos de Ventas (Pandas + Matplotlib) 📊

**Descripción:** Script de análisis de datos que procesa un CSV de ventas y genera visualizaciones estadísticas.

**Tecnologías:**
- pandas 2.2.0 (manipulación de datos)
- matplotlib 3.8.2 (visualización)

**Características:**
- ✅ Carga y análisis de datos CSV
- ✅ Cálculo de ventas totales por mes
- ✅ Identificación de productos más vendidos
- ✅ Generación de gráficos estadísticos
- ✅ Exportación de visualizaciones en PNG

**Archivos principales:**
```
Ejercicio2/
├── analisis.py         # Script de análisis
├── ventas.csv          # Datos de ejemplo (42 registros)
├── requirements.txt    # pandas, matplotlib
├── ventas_por_mes.png  # Gráfico generado
└── top5_productos.png  # Gráfico generado
```

**Resultados del análisis:**
- 📈 Ventas totales: €65,020.24 (4 meses)
- 🏆 Producto más vendido: Mouse (215 unidades)
- 💰 Mayor ingreso: Laptop (€26,999.70)

**Cómo ejecutar:**
```bash
cd Ejercicio2
pip install -r requirements.txt
python analisis.py
```

**Lo que aprendimos:**
- Manipulación de DataFrames con pandas
- Agrupación y agregación de datos
- Creación de gráficos con matplotlib
- Análisis estadístico básico
- Exportación de visualizaciones

---

### Ejercicio 3: Organizador de Archivos (Automatización) 📁

**Descripción:** Script que organiza automáticamente archivos en carpetas según su tipo/extensión.

**Tecnologías:**
- pathlib (manejo moderno de rutas)
- argparse (argumentos de línea de comandos)
- Python estándar (sin dependencias externas)

**Características:**
- ✅ Organiza archivos en 7 categorías automáticamente
- ✅ Modo prueba (--prueba) para vista previa
- ✅ Manejo inteligente de duplicados
- ✅ Estadísticas de archivos procesados
- ✅ Interfaz de línea de comandos

**Categorías soportadas:**
- 🖼️ Imágenes (.jpg, .png, .gif, .bmp, etc.)
- 📄 Documentos (.pdf, .docx, .txt, .xlsx, etc.)
- 🎬 Videos (.mp4, .avi, .mkv, .mov, etc.)
- 🎵 Música (.mp3, .wav, .flac, .aac, etc.)
- 📦 Comprimidos (.zip, .rar, .7z, .tar, etc.)
- ⚙️ Ejecutables (.exe, .msi, .bat, etc.)
- 💻 Código (.py, .js, .html, .css, etc.)

**Archivos principales:**
```
Ejercicio3/
├── organizar.py        # Script organizador
├── carpeta_prueba/     # Carpeta de prueba con 15 archivos
│   ├── Imagenes/      # (3 archivos)
│   ├── Documentos/    # (4 archivos)
│   ├── Videos/        # (2 archivos)
│   └── ...
└── INSTRUCCIONES.md
```

**Cómo ejecutar:**
```bash
cd Ejercicio3
# Modo prueba (recomendado primero)
python organizar.py -p carpeta_prueba --prueba

# Organizar realmente
python organizar.py -p carpeta_prueba
```

**Lo que aprendimos:**
- Manipulación del sistema de archivos con pathlib
- Creación de interfaces CLI con argparse
- Manejo de errores y casos especiales
- Organización de código en funciones
- Diseño de scripts reutilizables

---

### Ejercicio 4: Editor de Notas GUI (Tkinter) ✍️

**Descripción:** Aplicación de escritorio con interfaz gráfica para editar archivos de texto (similar a Notepad).

**Tecnologías:**
- Tkinter (GUI - incluido con Python)
- Python estándar

**Características:**
- ✅ Interfaz gráfica completa con menús
- ✅ Crear, abrir, guardar archivos
- ✅ Deshacer/Rehacer ilimitado
- ✅ Cortar, copiar, pegar
- ✅ Ajuste de tamaño de fuente (zoom)
- ✅ Detección de cambios sin guardar
- ✅ Atajos de teclado (Ctrl+S, Ctrl+O, etc.)
- ✅ Barra de estado informativa
- ✅ Soporte UTF-8

**Archivos principales:**
```
Ejercicio4/
├── notas.py            # Aplicación GUI
├── pruebas/            # Archivos de ejemplo
│   ├── ejemplo1.txt
│   ├── ejemplo2.py
│   └── ejemplo3.md
└── INSTRUCCIONES.md
```

**Atajos de teclado principales:**
- `Ctrl+N` - Nuevo archivo
- `Ctrl+O` - Abrir archivo
- `Ctrl+S` - Guardar
- `Ctrl+Z` - Deshacer
- `Ctrl+Y` - Rehacer
- `Ctrl++` / `Ctrl+-` - Zoom in/out

**Cómo ejecutar:**
```bash
cd Ejercicio4
python notas.py
```

**Lo que aprendimos:**
- Programación orientada a eventos con Tkinter
- Diseño de interfaces gráficas
- Gestión de menús y diálogos
- Manejo de eventos del teclado
- Arquitectura de aplicaciones GUI

---

## 🛠️ Tecnologías Utilizadas

### Lenguaje
- **Python 3.10+**

### Frameworks y Librerías
| Ejercicio | Tecnologías |
|-----------|-------------|
| Ejercicio 1 | Flask 3.1.2, Jinja2, HTML/CSS |
| Ejercicio 2 | pandas 2.2.0, matplotlib 3.8.2 |
| Ejercicio 3 | pathlib, argparse (stdlib) |
| Ejercicio 4 | Tkinter (stdlib) |

### Herramientas de Desarrollo
- **Cursor AI** - Editor de código con IA integrada
- **Git** - Control de versiones (opcional)

---

## 🤖 Cómo Usamos Cursor AI

### Proceso de Desarrollo

Durante el desarrollo de estos 4 ejercicios, utilizamos **Cursor AI** para:

#### 1. **Generación de Código Base**
```
Usuario: "Crea una aplicación Flask simple para gestionar tareas"
IA: [Genera app.py completo con rutas, funciones y estructura]
```

#### 2. **Explicación de Conceptos**
```
Usuario: "¿Cómo funciona el groupby de pandas?"
IA: [Explica con ejemplos y mejores prácticas]
```

#### 3. **Depuración y Corrección**
```
Usuario: "Tengo un error: UnicodeEncodeError con caracteres especiales"
IA: [Identifica el problema y sugiere solución con UTF-8]
```

#### 4. **Mejora de Código**
```
Usuario: "Añade manejo de archivos duplicados al organizador"
IA: [Implementa función obtener_nombre_unico() con lógica robusta]
```

#### 5. **Documentación Automática**
```
Usuario: "Crea un INSTRUCCIONES.md completo para el editor de notas"
IA: [Genera documentación de 9KB con ejemplos, tablas y guías]
```

### Ventajas Observadas

✅ **Velocidad de Desarrollo:** Código funcional en minutos vs horas
✅ **Calidad del Código:** Sigue mejores prácticas automáticamente
✅ **Documentación:** Genera docs completas sin esfuerzo
✅ **Aprendizaje:** Explica conceptos mientras codifica
✅ **Manejo de Errores:** Identifica y corrige problemas rápidamente

### Comandos de Cursor AI Utilizados

- **Generación:** "Crea un script que..."
- **Edición:** "Modifica la función X para..."
- **Corrección:** "Hay un error en línea Y, arréglalo"
- **Explicación:** "¿Qué hace esta línea de código?"
- **Documentación:** "Genera un README para..."

---

## 📦 Requisitos

### Requisitos Generales
```bash
Python 3.10 o superior
```

### Requisitos por Ejercicio

**Ejercicio 1:**
```bash
pip install flask
```

**Ejercicio 2:**
```bash
pip install pandas matplotlib
```

**Ejercicio 3:**
```bash
# Sin dependencias externas (solo Python estándar)
```

**Ejercicio 4:**
```bash
# Sin dependencias externas (Tkinter incluido con Python)
```

---

## 📁 Estructura del Proyecto

```
cursor2-IA/
│
├── README.md                    # Este archivo
│
├── Ejercicio1/                  # Gestor de Tareas Web
│   ├── app.py
│   ├── templates/
│   │   └── index.html
│   ├── requirements.txt
│   ├── iniciar.bat
│   ├── readme.md
│   └── INSTRUCCIONES.md
│
├── Ejercicio2/                  # Análisis de Datos
│   ├── analisis.py
│   ├── ventas.csv
│   ├── requirements.txt
│   ├── ventas_por_mes.png
│   ├── top5_productos.png
│   └── Readme.md
│
├── Ejercicio3/                  # Organizador de Archivos
│   ├── organizar.py
│   ├── carpeta_prueba/
│   │   ├── Imagenes/
│   │   ├── Documentos/
│   │   ├── Videos/
│   │   └── ...
│   ├── Readme.md
│   └── INSTRUCCIONES.md
│
└── Ejercicio4/                  # Editor de Notas GUI
    ├── notas.py
    ├── pruebas/
    │   ├── ejemplo1.txt
    │   ├── ejemplo2.py
    │   └── ejemplo3.md
    ├── Readme.md
    └── INSTRUCCIONES.md
```

---

## 🎓 Conclusiones

### Lo que Aprendimos

A través de estos 4 ejercicios prácticos desarrollados con **Cursor AI**, hemos demostrado:

1. **Versatilidad de Python**
   - Desarrollo web (Flask)
   - Ciencia de datos (pandas/matplotlib)
   - Automatización (scripts de sistema)
   - Aplicaciones GUI (Tkinter)

2. **Poder de la IA en el Desarrollo**
   - Acelera el proceso de codificación 10x
   - Genera código de alta calidad
   - Proporciona documentación automática
   - Facilita el aprendizaje de nuevas tecnologías

3. **Mejores Prácticas**
   - Estructura de proyectos profesional
   - Manejo de errores robusto
   - Código documentado y mantenible
   - Casos de prueba incluidos

### Habilidades Desarrolladas

| Área | Habilidades |
|------|-------------|
| **Web** | Rutas HTTP, Templates, Formularios |
| **Datos** | DataFrames, Visualización, Análisis |
| **Sistema** | Archivos, CLI, Automatización |
| **GUI** | Eventos, Widgets, Menús |
| **General** | Git, Debugging, Documentación |

### Siguiente Nivel

Ahora que dominamos los fundamentos, podemos:
- 🚀 Desplegar aplicaciones en la nube (Heroku, AWS)
- 📊 Trabajar con bases de datos (SQLite, PostgreSQL)
- 🔄 Crear APIs REST completas
- 🎨 Desarrollar interfaces web modernas (React + Flask)
- 🤖 Integrar más IA en nuestras aplicaciones

---

## 📝 Notas del Desarrollador

Este proyecto fue desarrollado como ejercicio práctico para demostrar:

1. **La efectividad de Cursor AI** para aprendizaje y desarrollo
2. **Cómo la IA puede acelerar** el desarrollo sin sacrificar calidad
3. **Diferentes paradigmas de Python** en un solo repositorio
4. **Documentación profesional** generada con asistencia de IA

Cada línea de código fue generada, revisada o mejorada con la asistencia de Cursor AI, demostrando que la IA no reemplaza al programador, sino que **amplifica sus capacidades**.

---

## 🤝 Contribuciones

Este es un proyecto educativo. Si deseas:
- Reportar errores
- Sugerir mejoras
- Añadir más ejercicios
- Mejorar la documentación

¡Todas las contribuciones son bienvenidas!

---

## 📄 Licencia

Este proyecto es de código abierto y está disponible para propósitos educativos.

---

## 🙏 Agradecimientos

- **Cursor AI** - Por proporcionar una herramienta excepcional de desarrollo con IA integrada
- **Python Community** - Por las increíbles librerías utilizadas

---

<div align="center">

**Desarrollado con 💙 usando Cursor AI**

*Demostrando que la IA es el mejor compañero de aprendizaje y desarrollo*

🐍 Python | 🤖 IA | ⚡ Cursor AI

</div>
