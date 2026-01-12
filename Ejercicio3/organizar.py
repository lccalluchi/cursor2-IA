"""
Organizador de Archivos - Script para organizar archivos por tipo
Organiza archivos en subcarpetas según su extensión
"""

import os
import argparse
from pathlib import Path
from collections import defaultdict

# Definir categorías de extensiones
CATEGORIAS = {
    "Imagenes": [".png", ".jpg", ".jpeg", ".gif", ".bmp", ".svg", ".webp", ".ico"],
    "Documentos": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".xls", ".pptx", ".ppt", ".odt", ".ods"],
    "Videos": [".mp4", ".avi", ".mkv", ".mov", ".wmv", ".flv", ".webm"],
    "Musica": [".mp3", ".wav", ".flac", ".aac", ".ogg", ".wma", ".m4a"],
    "Comprimidos": [".zip", ".rar", ".7z", ".tar", ".gz", ".bz2"],
    "Ejecutables": [".exe", ".msi", ".bat", ".sh", ".app", ".deb", ".rpm"],
    "Codigo": [".py", ".js", ".java", ".c", ".cpp", ".h", ".cs", ".php", ".html", ".css", ".json", ".xml", ".sql"],
}

# Crear mapeo inverso: extensión -> categoría
def crear_mapa_extensiones():
    """Crea un diccionario que mapea extensiones a categorías"""
    extension_a_categoria = {}
    for categoria, extensiones in CATEGORIAS.items():
        for ext in extensiones:
            extension_a_categoria[ext.lower()] = categoria
    return extension_a_categoria


def obtener_nombre_unico(destino_path):
    """Genera un nombre único si el archivo ya existe en el destino"""
    if not destino_path.exists():
        return destino_path

    # Separar nombre y extensión
    base = destino_path.stem
    extension = destino_path.suffix
    directorio = destino_path.parent
    contador = 1

    # Probar nombres con sufijos incrementales
    while True:
        nuevo_nombre = f"{base}_{contador}{extension}"
        nuevo_path = directorio / nuevo_nombre
        if not nuevo_path.exists():
            return nuevo_path
        contador += 1


def organizar_carpeta(carpeta_objetivo, modo_prueba=False, verbose=False):
    """
    Organiza archivos en la carpeta objetivo por tipo

    Args:
        carpeta_objetivo: Path o str de la carpeta a organizar
        modo_prueba: Si es True, solo muestra lo que haría sin mover archivos
        verbose: Si es True, muestra información detallada
    """
    carpeta_objetivo = Path(carpeta_objetivo)

    # Validar que la carpeta existe
    if not carpeta_objetivo.exists():
        print(f"[ERROR] La carpeta '{carpeta_objetivo}' no existe")
        return

    if not carpeta_objetivo.is_dir():
        print(f"[ERROR] '{carpeta_objetivo}' no es una carpeta")
        return

    print("="*70)
    print("ORGANIZADOR DE ARCHIVOS")
    print("="*70)
    print(f"Carpeta objetivo: {carpeta_objetivo}")
    if modo_prueba:
        print("[MODO PRUEBA] No se moveran archivos realmente")
    print("="*70)
    print()

    # Crear mapa de extensiones
    extension_a_categoria = crear_mapa_extensiones()

    # Listar todos los archivos (no directorios)
    archivos = [f for f in carpeta_objetivo.iterdir() if f.is_file()]

    # Excluir el script mismo
    nombre_script = Path(__file__).name
    archivos = [f for f in archivos if f.name != nombre_script]

    if not archivos:
        print("[INFO] No se encontraron archivos para organizar")
        return

    print(f"[INFO] Se encontraron {len(archivos)} archivos para organizar\n")

    # Estadísticas
    estadisticas = defaultdict(int)
    archivos_movidos = 0
    archivos_renombrados = 0

    # Procesar cada archivo
    for archivo in archivos:
        # Obtener extensión en minúsculas
        ext = archivo.suffix.lower()

        # Determinar categoría
        categoria = extension_a_categoria.get(ext, "Otros")

        # Crear directorio de categoría si no existe
        destino_dir = carpeta_objetivo / categoria

        if not modo_prueba:
            destino_dir.mkdir(exist_ok=True)

        # Ruta completa de destino
        destino_path = destino_dir / archivo.name

        # Verificar si necesitamos renombrar por duplicado
        renombrado = False
        if destino_path.exists() and destino_path != archivo:
            destino_path = obtener_nombre_unico(destino_path)
            renombrado = True
            archivos_renombrados += 1

        # Mover archivo
        try:
            if not modo_prueba:
                archivo.rename(destino_path)

            # Mostrar acción
            mensaje = f"[OK] {archivo.name} -> {categoria}/"
            if renombrado:
                mensaje += f" (renombrado a {destino_path.name})"

            if verbose or modo_prueba:
                print(mensaje)

            estadisticas[categoria] += 1
            archivos_movidos += 1

        except Exception as e:
            print(f"[ERROR] No se pudo mover {archivo.name}: {e}")

    # Mostrar resumen
    print("\n" + "="*70)
    print("RESUMEN")
    print("="*70)
    print(f"Archivos procesados: {archivos_movidos}/{len(archivos)}")
    if archivos_renombrados > 0:
        print(f"Archivos renombrados por duplicados: {archivos_renombrados}")
    print("\nArchivos por categoria:")
    print("-"*70)
    for categoria in sorted(estadisticas.keys()):
        print(f"  {categoria:<20}: {estadisticas[categoria]:>3} archivos")
    print("="*70)

    if modo_prueba:
        print("\n[MODO PRUEBA] Ejecuta sin '--prueba' para organizar realmente")


def main():
    """Función principal con argumentos de línea de comandos"""
    parser = argparse.ArgumentParser(
        description="Organiza archivos en carpetas segun su extension",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos de uso:
  python organizar.py                          # Organiza carpeta actual
  python organizar.py -p carpeta_prueba        # Organiza carpeta especifica
  python organizar.py --prueba                 # Modo prueba (no mueve archivos)
  python organizar.py -v                       # Modo verbose (muestra detalles)
  python organizar.py -p "C:\\Users\\Usuario\\Downloads"  # Organiza Descargas
        """
    )

    parser.add_argument(
        "-p", "--path",
        type=str,
        default=".",
        help="Ruta de la carpeta a organizar (default: carpeta actual)"
    )

    parser.add_argument(
        "--prueba",
        action="store_true",
        help="Modo prueba: muestra lo que haria sin mover archivos"
    )

    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Muestra informacion detallada de cada archivo movido"
    )

    args = parser.parse_args()

    # Ejecutar organizador
    organizar_carpeta(
        carpeta_objetivo=args.path,
        modo_prueba=args.prueba,
        verbose=args.verbose
    )


if __name__ == "__main__":
    main()
