# Gestor de Tareas - Instrucciones de Uso

## Configuración Completada

El proyecto ya está completamente configurado y listo para usar:

- Entorno virtual creado en `/venv`
- Flask instalado (versión 3.1.2)
- Aplicación Flask creada (`app.py`)
- Plantilla HTML creada (`templates/index.html`)
- Dependencias guardadas en `requirements.txt`

## Cómo Usar la Aplicación

### Opción 1: Usar el script de inicio (más fácil)
```bash
./iniciar.bat
```

### Opción 2: Ejecutar manualmente
```bash
# Activar el entorno virtual
venv\Scripts\activate

# Ejecutar la aplicación
python app.py
```

## Acceder a la Aplicación

Una vez iniciada, abre tu navegador y ve a:
**http://127.0.0.1:5000**

## Funcionalidades

- **Agregar tarea**: Escribe el nombre de la tarea en el campo de texto y presiona "Agregar"
- **Completar tarea**: Haz clic en el enlace "[Completar]" junto a la tarea
- **Visualizar tareas**: Las tareas incompletas aparecen primero, las completadas aparecen tachadas

## Detener la Aplicación

Presiona `Ctrl+C` en la terminal donde está corriendo Flask

## Reinstalar Dependencias (si es necesario)

```bash
venv\Scripts\activate
pip install -r requirements.txt
```

## Estructura del Proyecto

```
cursor2-IA/
├── venv/                  # Entorno virtual
├── templates/
│   └── index.html        # Plantilla HTML
├── app.py                # Aplicación Flask
├── requirements.txt      # Dependencias
├── readme.md            # Descripción original del proyecto
├── INSTRUCCIONES.md     # Este archivo
└── iniciar.bat          # Script de inicio rápido
```

## Notas Importantes

- Las tareas se guardan en memoria, se perderán al reiniciar la aplicación
- Para un proyecto en producción, usa una base de datos real (SQLite, PostgreSQL, etc.)
- El modo debug está activado para facilitar el desarrollo
