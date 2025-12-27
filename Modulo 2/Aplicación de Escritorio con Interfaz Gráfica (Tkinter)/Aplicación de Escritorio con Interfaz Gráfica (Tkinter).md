# 🖥️ Aplicación de Escritorio con Interfaz Gráfica (Tkinter)

## Descripción
En este ejemplo abordamos la creación de una aplicación de escritorio con GUI (interfaz gráfica) usando **Tkinter**, la biblioteca gráfica estándar de Python. Crearemos un **bloc de notas** (notepad) sencillo: una ventana con área de texto multilínea para escribir notas, con funciones para abrir y guardar archivos de texto.

Esto muestra que Python y Cursor no solo sirven para código de consola o web, sino también para aplicaciones con interfaces tradicionales.

---

## 🏁 Pasos de desarrollo

### 1️⃣ Configuración inicial
- Tkinter viene incluido con Python. No necesitas instalar nada extra.
- Crea un archivo `notas.py`.
- Se recomienda estructurar el código usando Programación Orientada a Objetos (POO), creando una clase `EditorNotas` que herede de `tk.Tk`.

---

### 2️⃣ Código base de la aplicación

```python
import tkinter as tk
from tkinter import filedialog, messagebox

class EditorNotas(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Editor de Notas")
        self.geometry("600x400")
        # Área de texto
        self.text_area = tk.Text(self)
        self.text_area.pack(expand=True, fill=tk.BOTH)
        # Menú
        self.crear_menu()

    def crear_menu(self):
        menubar = tk.Menu(self)
        filemenu = tk.Menu(menubar, tearoff=0)
        filemenu.add_command(label="Abrir", command=self.abrir_archivo)
        filemenu.add_command(label="Guardar", command=self.guardar_archivo)
        filemenu.add_separator()
        filemenu.add_command(label="Salir", command=self.quit)
        menubar.add_cascade(label="Archivo", menu=filemenu)
        self.config(menu=menubar)

    def abrir_archivo(self):
        filepath = filedialog.askopenfilename(
            filetypes=[("Archivos de texto","*.txt"), ("Todos los archivos","*.*")]
        )
        if not filepath:
            return
        try:
            with open(filepath, "r", encoding="utf-8") as file:
                contenido = file.read()
            self.text_area.delete(1.0, tk.END)
            self.text_area.insert(tk.END, contenido)
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo abrir el archivo:\n{e}")

    def guardar_archivo(self):
        filepath = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Archivos de texto","*.txt"), ("Todos los archivos","*.*")]
        )
        if not filepath:
            return
        try:
            contenido = self.text_area.get(1.0, tk.END)
            with open(filepath, "w", encoding="utf-8") as file:
                file.write(contenido)
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo guardar el archivo:\n{e}")

if __name__ == "__main__":
    app = EditorNotas()
    app.mainloop()
```

---

### 3️⃣ Explicación del código
- `tk.Tk`: ventana principal.
- `tk.Text`: área de texto multilínea que ocupa todo.
- Menú (Archivo) permite Abrir, Guardar y Salir.
- `filedialog`: permite seleccionar archivos a abrir o guardar.
- Manejo de errores: muestra alertas con messagebox.
- `mainloop()`: mantiene abierta la ventana respondiendo a eventos.

---

## 🧪 Probar la aplicación
1. Ejecuta `python notas.py`. Debería abrirse una ventana vacía.
2. El menú “Archivo” tendrá opciones Abrir, Guardar y Salir.
3. Escribe en el área de texto y prueba guardar (abre diálogo, guarda el archivo, verifica el contenido).
4. Prueba Abrir para cargar texto de archivos.
5. Maneja errores: intenta abrir un archivo no-texto para ver el messagebox de error.
6. Salir cierra la app.

---

## ⭐ Mejoras posibles
- Añadir "Guardar como...".
- Preguntar “¿Desea guardar cambios antes de salir?” (usar un flag de cambios y `protocol("WM_DELETE_WINDOW", handler)`).
- Menú Editar con cortar, copiar, pegar.
- Numerar líneas, cambiar fuente, más opciones de personalización.
- Internacionalización (ya está en español).
- ¡Incluso integración con IA! (botón de ayuda/redacción vía API externa, idea avanzada).

---

## 🤓 Reflexión y aprendizaje
Has creado tu primera GUI en Python. Recuerda que la lógica en GUIs es dirigida por eventos (clicks, entradas, etc.). No dudes en usar la IA o Cursor para pedir ayuda sobre atajos de Tkinter, nuevas funciones o solucionar dudas específicas.

Con este ejemplo, ya puedes extender tu aplicación, combinarla con otras herramientas de Python y experimentar nuevos desafíos en desarrollo de interfaces gráficas.
