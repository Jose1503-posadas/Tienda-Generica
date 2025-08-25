import tkinter as tk

class Menu:
    def __init__(self):
        self.opciones = []
        self.selected_option = None

    def mostrar_opciones(self):
        if len(self.opciones) < 1:
            return 0

        self.root = tk.Tk()
        self.root.title("Supermercado")
        self.root.geometry("300x300")

        tk.Label(self.root, text="Seleccione una opción:", font=("Helvetica", 14)).pack(pady=10)

        button_width = 40
        button_height = 2
        button_bg = "lightblue"

        for i, opcion in enumerate(self.opciones):
            tk.Button(self.root, text=opcion, width=button_width, height=button_height, bg=button_bg, 
                      command=lambda i=i: self.obtener_opcion(i+1)).pack(pady=5)

        self.root.mainloop()
        return self.selected_option

    def obtener_opcion(self, opcion=None):
        if opcion is not None:
            self.selected_option = opcion
            self.root.destroy()