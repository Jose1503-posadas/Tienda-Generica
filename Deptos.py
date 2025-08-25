#import de biblioteca - interfaz grafica
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import os

from departamento import Departamento
from MenuDepto import MenuDepto
from utilerias import LectorDeArchivo

class depto_opciones:
    def __init__(self):
        self.menu_depto = MenuDepto()

    def depto_menu(self):
        while True:
            opcion = self.menu_depto.mostrar_opciones()
            if opcion == 1:
                self.alta_depto()
            elif opcion == 2:
                self.consultar_depto()
            elif opcion == 3:
                self.baja_depto()
            elif opcion == 4:
                break

    def extraer_datos_depto(self, departamentos_string):
        departamentos = []
        for linea in departamentos_string:
            tokens_linea = linea.strip().split(",")
            if len(tokens_linea) >= 3:
                clave_depto = tokens_linea[0]
                nombre = tokens_linea[1]
                profesor = tokens_linea[2]
                depa = Departamento(clave_depto, nombre, profesor)
                departamentos.append(depa)
        return departamentos

       
    def alta_depto(self):
        def guardar_depto():
            clave_dep = clave_dep_entry.get()
            nombre = nombre_entry.get()
            proveedor = proveedor_entry.get()

            depa = Departamento(clave_dep, nombre, proveedor)
            
            #Agregar a deptos.txt el nuevo deprtamento
            if depa.guardar_en_archivo("deptos.txt"):
                messagebox.showinfo("Éxito", f"El departameto fue dado de alta con la clave: {clave_dep}")
            else:
                messagebox.showerror("Error", "El departamento no fue dado de alta")

            # Crear un archivo adicional con el nombre basado en clave_dep sin guardar nada en él
            nombre_archivo = f"{clave_dep}ProductosDepto.txt"
            
            with open(nombre_archivo, 'w') as file:
                    pass  # Solo se crea el archivo vacío
            
            root.destroy()

        # Crear una nueva ventana
        root = tk.Tk()
        root.title("Alta de departamentos")

        # Crear y colocar widgets
        tk.Label(root, text="Clave del departamento:").grid(row=0, column=0, padx=10, pady=10)
        tk.Label(root, text="Nombre del departamento:").grid(row=1, column=0, padx=10, pady=10)
        tk.Label(root, text="Profesor:").grid(row=2, column=0, padx=10, pady=10)

        clave_dep_entry = tk.Entry(root)
        clave_dep_entry.grid(row=0, column=1, padx=10, pady=10)

        nombre_entry = tk.Entry(root)
        nombre_entry.grid(row=1, column=1, padx=10, pady=10)

        proveedor_entry = tk.Entry(root)
        proveedor_entry.grid(row=2, column=1, padx=10, pady=10)

        submit_button = tk.Button(root, text="Guardar departamento", command=guardar_depto)
        submit_button.grid(row=3, columnspan=2, pady=10)

        root.mainloop() 

    def consultar_depto(self):
        departamentos = []
        try:
            with open("deptos.txt", "r") as file:
                departamentos = file.readlines()
            departamentos = [depas.strip().split(',') for depas in departamentos]
        except FileNotFoundError:
            messagebox.showerror("Error", "El archivo no se encuentro.")
            return

        # Configuración de la interfaz gráfica
        root = tk.Tk()
        root.title("Consulta de departamentos")

        label = tk.Label(root, text="-LISTA DE DEPARTAMENTOS-")
        label.pack(pady=10)

        # Configuración de la tabla
        frame = tk.Frame(root)
        frame.pack(pady=7)

        tree = ttk.Treeview(frame, columns=("Clave", "Nombre", "Profesor"), show='headings')
        tree.heading("Clave", text="Clave")
        tree.heading("Nombre", text="Nombre")
        tree.heading("Profesor", text="Profesor")
        tree.pack()

        for depas in departamentos:
            tree.insert("", "end", values=(depas[0], depas[1], depas[2]))

        root.mainloop()
    
    def actualizar_productos(self, departamentos):
        archivo = "deptos.txt"
        with open(archivo, 'w') as file:
            for departamento in departamentos:
                file.write(f"{departamento.get_clave_dep()},{departamento.get_nombre()},{departamento.get_profesor()}\n")
    
    def baja_depto(self):
        def eliminar_depa():
            clave_dep = ID_entry.get()
            lector_de_archivo = LectorDeArchivo("deptos.txt")
            departamentos_string = lector_de_archivo.leer_archivo()
            productos = self.extraer_datos_depto(departamentos_string)

            depa_encontrado = False
            for departamento in productos:
                if departamento.get_clave_dep() == clave_dep:
                    productos.remove(departamento)
                    depa_encontrado = True
                    break

            if depa_encontrado:
                self.actualizar_productos(productos)
                messagebox.showinfo("Éxito", f"El departamento con clave {clave_dep} fue dado de baja.")
            else:
                messagebox.showerror("Error", f"No se encontró un departamento con la clave {clave_dep}.")

            # Intentar eliminar el archivo asociado
            nombre_archivo = f"{clave_dep}ProductosDepto.txt"
            os.remove(nombre_archivo)

            root.destroy()

        root = tk.Tk()
        root.title("Baja de Departamentos")

        tk.Label(root, text="ID del departamento:").grid(row=0, column=0, padx=10, pady=10)

        ID_entry = tk.Entry(root)
        ID_entry.grid(row=0, column=1, padx=10, pady=10)

        submit_button = tk.Button(root, text="Dar de baja", command=eliminar_depa)
        submit_button.grid(row=2, columnspan=2, pady=10)

        root.mainloop()
