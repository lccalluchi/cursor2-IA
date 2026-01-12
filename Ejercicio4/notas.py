"""
Editor de Notas - Aplicación GUI con Tkinter
Una aplicación simple de bloc de notas con interfaz gráfica
"""

import tkinter as tk
from tkinter import filedialog, messagebox, font
import os


class EditorNotas(tk.Tk):
    """Clase principal del editor de notas"""

    def __init__(self):
        super().__init__()

        # Configuración de la ventana
        self.title("Editor de Notas")
        self.geometry("800x600")

        # Variables de estado
        self.archivo_actual = None
        self.contenido_guardado = True

        # Configurar icono (si está disponible)
        try:
            # En Windows, usar el icono predeterminado
            if os.name == 'nt':
                self.iconbitmap(default='notepad.ico')
        except:
            pass

        # Crear widgets
        self.crear_area_texto()
        self.crear_menu()
        self.crear_barra_estado()

        # Configurar eventos
        self.text_area.bind('<<Modified>>', self.on_texto_modificado)
        self.protocol("WM_DELETE_WINDOW", self.al_cerrar)

        # Actualizar título
        self.actualizar_titulo()

    def crear_area_texto(self):
        """Crea el área de texto principal con scrollbar"""
        # Frame para contener el texto y scrollbar
        frame = tk.Frame(self)
        frame.pack(expand=True, fill=tk.BOTH, padx=5, pady=5)

        # Scrollbar vertical
        scrollbar = tk.Scrollbar(frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Área de texto
        self.text_area = tk.Text(
            frame,
            wrap=tk.WORD,
            undo=True,
            font=("Consolas", 11),
            yscrollcommand=scrollbar.set
        )
        self.text_area.pack(expand=True, fill=tk.BOTH)

        # Configurar scrollbar
        scrollbar.config(command=self.text_area.yview)

        # Configurar colores
        self.text_area.config(
            bg="#FFFFFF",
            fg="#000000",
            insertbackground="#000000",
            selectbackground="#0078D7",
            selectforeground="#FFFFFF"
        )

    def crear_menu(self):
        """Crea la barra de menú"""
        menubar = tk.Menu(self)

        # Menú Archivo
        menu_archivo = tk.Menu(menubar, tearoff=0)
        menu_archivo.add_command(
            label="Nuevo",
            command=self.nuevo_archivo,
            accelerator="Ctrl+N"
        )
        menu_archivo.add_command(
            label="Abrir...",
            command=self.abrir_archivo,
            accelerator="Ctrl+O"
        )
        menu_archivo.add_command(
            label="Guardar",
            command=self.guardar_archivo,
            accelerator="Ctrl+S"
        )
        menu_archivo.add_command(
            label="Guardar como...",
            command=self.guardar_como,
            accelerator="Ctrl+Shift+S"
        )
        menu_archivo.add_separator()
        menu_archivo.add_command(
            label="Salir",
            command=self.al_cerrar,
            accelerator="Alt+F4"
        )
        menubar.add_cascade(label="Archivo", menu=menu_archivo)

        # Menú Edición
        menu_edicion = tk.Menu(menubar, tearoff=0)
        menu_edicion.add_command(
            label="Deshacer",
            command=self.deshacer,
            accelerator="Ctrl+Z"
        )
        menu_edicion.add_command(
            label="Rehacer",
            command=self.rehacer,
            accelerator="Ctrl+Y"
        )
        menu_edicion.add_separator()
        menu_edicion.add_command(
            label="Cortar",
            command=self.cortar,
            accelerator="Ctrl+X"
        )
        menu_edicion.add_command(
            label="Copiar",
            command=self.copiar,
            accelerator="Ctrl+C"
        )
        menu_edicion.add_command(
            label="Pegar",
            command=self.pegar,
            accelerator="Ctrl+V"
        )
        menu_edicion.add_separator()
        menu_edicion.add_command(
            label="Seleccionar todo",
            command=self.seleccionar_todo,
            accelerator="Ctrl+A"
        )
        menubar.add_cascade(label="Edicion", menu=menu_edicion)

        # Menú Formato
        menu_formato = tk.Menu(menubar, tearoff=0)
        menu_formato.add_command(
            label="Aumentar fuente",
            command=self.aumentar_fuente,
            accelerator="Ctrl++"
        )
        menu_formato.add_command(
            label="Disminuir fuente",
            command=self.disminuir_fuente,
            accelerator="Ctrl+-"
        )
        menu_formato.add_command(
            label="Fuente predeterminada",
            command=self.fuente_predeterminada,
            accelerator="Ctrl+0"
        )
        menubar.add_cascade(label="Formato", menu=menu_formato)

        # Menú Ayuda
        menu_ayuda = tk.Menu(menubar, tearoff=0)
        menu_ayuda.add_command(label="Acerca de", command=self.acerca_de)
        menubar.add_cascade(label="Ayuda", menu=menu_ayuda)

        self.config(menu=menubar)

        # Atajos de teclado
        self.bind('<Control-n>', lambda e: self.nuevo_archivo())
        self.bind('<Control-o>', lambda e: self.abrir_archivo())
        self.bind('<Control-s>', lambda e: self.guardar_archivo())
        self.bind('<Control-Shift-S>', lambda e: self.guardar_como())
        self.bind('<Control-z>', lambda e: self.deshacer())
        self.bind('<Control-y>', lambda e: self.rehacer())
        self.bind('<Control-a>', lambda e: self.seleccionar_todo())
        self.bind('<Control-plus>', lambda e: self.aumentar_fuente())
        self.bind('<Control-minus>', lambda e: self.disminuir_fuente())
        self.bind('<Control-0>', lambda e: self.fuente_predeterminada())

    def crear_barra_estado(self):
        """Crea la barra de estado en la parte inferior"""
        self.barra_estado = tk.Label(
            self,
            text="Listo",
            anchor=tk.W,
            relief=tk.SUNKEN,
            bd=1
        )
        self.barra_estado.pack(side=tk.BOTTOM, fill=tk.X)

    def actualizar_titulo(self):
        """Actualiza el título de la ventana"""
        nombre_archivo = os.path.basename(self.archivo_actual) if self.archivo_actual else "Sin título"
        modificado = "*" if not self.contenido_guardado else ""
        self.title(f"{modificado}{nombre_archivo} - Editor de Notas")

    def on_texto_modificado(self, event=None):
        """Maneja el evento de modificación del texto"""
        if self.text_area.edit_modified():
            self.contenido_guardado = False
            self.actualizar_titulo()
            self.text_area.edit_modified(False)

    def nuevo_archivo(self):
        """Crea un nuevo archivo"""
        if not self.contenido_guardado:
            respuesta = messagebox.askyesnocancel(
                "Guardar cambios",
                "Desea guardar los cambios antes de crear un nuevo archivo?"
            )
            if respuesta is None:  # Cancelar
                return
            elif respuesta:  # Sí
                self.guardar_archivo()

        self.text_area.delete(1.0, tk.END)
        self.archivo_actual = None
        self.contenido_guardado = True
        self.actualizar_titulo()
        self.barra_estado.config(text="Nuevo archivo creado")

    def abrir_archivo(self):
        """Abre un archivo existente"""
        if not self.contenido_guardado:
            respuesta = messagebox.askyesnocancel(
                "Guardar cambios",
                "Desea guardar los cambios antes de abrir otro archivo?"
            )
            if respuesta is None:  # Cancelar
                return
            elif respuesta:  # Sí
                self.guardar_archivo()

        filepath = filedialog.askopenfilename(
            title="Abrir archivo",
            filetypes=[
                ("Archivos de texto", "*.txt"),
                ("Archivos Python", "*.py"),
                ("Archivos Markdown", "*.md"),
                ("Todos los archivos", "*.*")
            ]
        )

        if not filepath:
            return

        try:
            with open(filepath, "r", encoding="utf-8") as file:
                contenido = file.read()

            self.text_area.delete(1.0, tk.END)
            self.text_area.insert(tk.END, contenido)
            self.archivo_actual = filepath
            self.contenido_guardado = True
            self.actualizar_titulo()
            self.barra_estado.config(text=f"Archivo abierto: {filepath}")

        except UnicodeDecodeError:
            messagebox.showerror(
                "Error de codificacion",
                "El archivo no puede ser decodificado como UTF-8.\n"
                "Puede ser un archivo binario o usar otra codificacion."
            )
        except Exception as e:
            messagebox.showerror(
                "Error",
                f"No se pudo abrir el archivo:\n{e}"
            )

    def guardar_archivo(self):
        """Guarda el archivo actual"""
        if self.archivo_actual:
            self._guardar_en_archivo(self.archivo_actual)
        else:
            self.guardar_como()

    def guardar_como(self):
        """Guarda el archivo con un nombre nuevo"""
        filepath = filedialog.asksaveasfilename(
            title="Guardar archivo",
            defaultextension=".txt",
            filetypes=[
                ("Archivos de texto", "*.txt"),
                ("Archivos Python", "*.py"),
                ("Archivos Markdown", "*.md"),
                ("Todos los archivos", "*.*")
            ]
        )

        if not filepath:
            return

        self._guardar_en_archivo(filepath)
        self.archivo_actual = filepath
        self.actualizar_titulo()

    def _guardar_en_archivo(self, filepath):
        """Guarda el contenido en el archivo especificado"""
        try:
            contenido = self.text_area.get(1.0, tk.END)
            # Eliminar el salto de línea extra que añade Tkinter
            if contenido.endswith('\n'):
                contenido = contenido[:-1]

            with open(filepath, "w", encoding="utf-8") as file:
                file.write(contenido)

            self.contenido_guardado = True
            self.actualizar_titulo()
            self.barra_estado.config(text=f"Archivo guardado: {filepath}")

        except Exception as e:
            messagebox.showerror(
                "Error",
                f"No se pudo guardar el archivo:\n{e}"
            )

    def deshacer(self):
        """Deshace la última acción"""
        try:
            self.text_area.edit_undo()
        except:
            pass

    def rehacer(self):
        """Rehace la última acción deshecha"""
        try:
            self.text_area.edit_redo()
        except:
            pass

    def cortar(self):
        """Corta el texto seleccionado"""
        try:
            self.text_area.event_generate("<<Cut>>")
        except:
            pass

    def copiar(self):
        """Copia el texto seleccionado"""
        try:
            self.text_area.event_generate("<<Copy>>")
        except:
            pass

    def pegar(self):
        """Pega el texto del portapapeles"""
        try:
            self.text_area.event_generate("<<Paste>>")
        except:
            pass

    def seleccionar_todo(self):
        """Selecciona todo el texto"""
        self.text_area.tag_add(tk.SEL, "1.0", tk.END)
        self.text_area.mark_set(tk.INSERT, "1.0")
        self.text_area.see(tk.INSERT)
        return 'break'

    def aumentar_fuente(self):
        """Aumenta el tamaño de la fuente"""
        fuente_actual = font.Font(font=self.text_area['font'])
        nuevo_tamano = fuente_actual.actual()['size'] + 2
        if nuevo_tamano <= 72:
            self.text_area.config(font=(fuente_actual.actual()['family'], nuevo_tamano))
            self.barra_estado.config(text=f"Tamano de fuente: {nuevo_tamano}")

    def disminuir_fuente(self):
        """Disminuye el tamaño de la fuente"""
        fuente_actual = font.Font(font=self.text_area['font'])
        nuevo_tamano = fuente_actual.actual()['size'] - 2
        if nuevo_tamano >= 6:
            self.text_area.config(font=(fuente_actual.actual()['family'], nuevo_tamano))
            self.barra_estado.config(text=f"Tamano de fuente: {nuevo_tamano}")

    def fuente_predeterminada(self):
        """Restaura la fuente predeterminada"""
        self.text_area.config(font=("Consolas", 11))
        self.barra_estado.config(text="Fuente restaurada a predeterminada")

    def acerca_de(self):
        """Muestra información sobre la aplicación"""
        messagebox.showinfo(
            "Acerca de",
            "Editor de Notas v1.0\n\n"
            "Un editor de texto simple con interfaz grafica.\n\n"
            "Desarrollado con Python y Tkinter\n"
            "Ejercicio 4 - Curso de Python"
        )

    def al_cerrar(self):
        """Maneja el evento de cierre de la ventana"""
        if not self.contenido_guardado:
            respuesta = messagebox.askyesnocancel(
                "Guardar cambios",
                "Desea guardar los cambios antes de salir?"
            )
            if respuesta is None:  # Cancelar
                return
            elif respuesta:  # Sí
                self.guardar_archivo()
                if not self.contenido_guardado:  # Usuario canceló el guardar
                    return

        self.destroy()


def main():
    """Función principal"""
    app = EditorNotas()
    app.mainloop()


if __name__ == "__main__":
    main()
