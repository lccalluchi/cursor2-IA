@echo off
echo ========================================
echo   Gestor de Tareas - Iniciando...
echo ========================================
echo.

REM Activar entorno virtual y ejecutar Flask
call venv\Scripts\activate.bat
echo Entorno virtual activado.
echo.
echo Iniciando aplicacion Flask...
echo Abre tu navegador en: http://127.0.0.1:5000
echo.
echo Presiona Ctrl+C para detener la aplicacion
echo ========================================
echo.
python app.py
