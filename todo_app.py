import tkinter as tk
from tkinter import messagebox
from tkinter.font import Font

class TodoApp:
    def __init__(self, root):
        """
        Inicializa la aplicación y configura la ventana principal.
        """
        self.root = root
        self.root.title("Lista de Tareas")
        
        # Configuración del diseño responsivo con grid
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(1, weight=1)

        # Usamos una fuente personalizada para una mejor estética
        self.main_font = Font(family="Helvetica", size=14)

        # Contenedor para los widgets de entrada y botón de añadir
        input_frame = tk.Frame(self.root, padx=10, pady=10)
        input_frame.grid(row=0, column=0, sticky="ew")

        # Widget de entrada de texto
        self.task_entry = tk.Entry(input_frame, width=40, font=self.main_font)
        self.task_entry.pack(side=tk.LEFT, expand=True, fill=tk.X)
        self.task_entry.bind("<Return>", self.add_task_event)  # Permite añadir tareas con la tecla Enter

        # Botón para añadir tareas
        add_button = tk.Button(input_frame, text="Añadir Tarea", command=self.add_task, font=self.main_font)
        add_button.pack(side=tk.LEFT, padx=(10, 0))

        # Lista de tareas (ListBox) con scrollbar
        list_frame = tk.Frame(self.root)
        list_frame.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)
        list_frame.columnconfigure(0, weight=1)
        list_frame.rowconfigure(0, weight=1)
        
        self.task_listbox = tk.Listbox(list_frame, height=15, width=50, font=self.main_font)
        self.task_listbox.grid(row=0, column=0, sticky="nsew")

        # Scrollbar para la lista de tareas
        scrollbar = tk.Scrollbar(list_frame, orient=tk.VERTICAL)
        scrollbar.grid(row=0, column=1, sticky="ns")
        self.task_listbox.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.task_listbox.yview)

        # Contenedor para los botones de acción
        button_frame = tk.Frame(self.root, padx=10, pady=10)
        button_frame.grid(row=2, column=0, sticky="ew")

        # Botones de acción
        complete_button = tk.Button(button_frame, text="Marcar Completada", command=self.complete_task, font=self.main_font)
        complete_button.pack(side=tk.LEFT, expand=True, fill=tk.X)
        
        delete_button = tk.Button(button_frame, text="Eliminar Tarea", command=self.delete_task, font=self.main_font)
        delete_button.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=10)


    def add_task_event(self, event):
        """Maneja el evento de la tecla Enter para añadir una tarea."""
        self.add_task()

    def add_task(self):
        """
        Añade una nueva tarea a la lista.
        """
        task = self.task_entry.get()
        if task:
            self.task_listbox.insert(tk.END, task)
            self.task_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Advertencia", "Debes ingresar una tarea.")

    def delete_task(self):
        """
        Elimina la tarea seleccionada de la lista.
        """
        try:
            selected_task_index = self.task_listbox.curselection()[0]
            self.task_listbox.delete(selected_task_index)
        except IndexError:
            messagebox.showwarning("Advertencia", "Debes seleccionar una tarea para eliminar.")

    def complete_task(self):
        """
        Marca la tarea seleccionada como completada (subrayándola o tachándola).
        Este método es un ejemplo de cómo implementar un cambio de estado.
        """
        try:
            selected_task_index = self.task_listbox.curselection()[0]
            task_text = self.task_listbox.get(selected_task_index)
            
            # Cambiar el estilo del texto para simular una tarea completada
            # Nota: Esto es una simplificación, Listbox no soporta tachado por defecto.
            # Aquí la marcamos con un prefijo.
            if "✔ " not in task_text:
                self.task_listbox.delete(selected_task_index)
                self.task_listbox.insert(selected_task_index, f"✔ {task_text}")
        except IndexError:
            messagebox.showwarning("Advertencia", "Debes seleccionar una tarea para marcar como completada.")

if __name__ == '__main__':
    # Crea la ventana principal de Tkinter
    root = tk.Tk()
    # Inicializa la aplicación
    app = TodoApp(root)
    # Inicia el bucle de la aplicación
    root.mainloop()
