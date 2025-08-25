#import de biblioteca - interfaz grafica
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

#import desde otros archivos .py
from MenuProductos import MenuProductos
from producto import Producto
from utilerias import LectorDeArchivo

class Productos_opciones:
    def __init__(self):
        self.menu_productos = MenuProductos()

    def productos_menu(self):
        while True:
            opcion = self.menu_productos.mostrar_opciones()
            if opcion == 1:
                self.alta_productos()
            elif opcion == 2:
                self.consultar_productos()
            elif opcion == 3:
                self.baja_producto()
            elif opcion == 4:
                break

    def extraer_datos_producto(self, productos_string):
        productos = []
        for linea in productos_string:
            tokens_linea = linea.strip().split(",")
            if len(tokens_linea) >= 3:
                clave_prod = int(tokens_linea[0])
                nombre = tokens_linea[1]
                proveedor = tokens_linea[2]
                producto = Producto(clave_prod, nombre, proveedor)
                productos.append(producto)
        return productos

    def genera_clave_prod(self):
        clave = 0
        lector_de_archivo = LectorDeArchivo("Productos.txt")
        productos_string = lector_de_archivo.leer_archivo()
        productos = self.extraer_datos_producto(productos_string)
        if len(productos) == 0:
            clave = 1
        else:
            clave = productos[-1].get_clave_prod() + 1
        return clave

    def alta_productos(self):
        def guardar_producto():
            clave_prod = self.genera_clave_prod()
            nombre = nombre_entry.get()
            proveedor = proveedor_entry.get()
            producto = Producto(clave_prod, nombre, proveedor)
            
            if producto.guardar_en_archivo("Productos.txt"):
                messagebox.showinfo("Éxito", f"El producto fue dado de alta con la clave: {clave_prod}")
            else:
                messagebox.showerror("Error", "El producto no fue dado de alta")
            root.destroy()

        # Crear una nueva ventana
        root = tk.Tk()
        root.title("Alta de Productos")

        # Crear y colocar widgets
        tk.Label(root, text="Nombre del producto:").grid(row=0, column=0, padx=10, pady=10)
        tk.Label(root, text="Proveedor:").grid(row=1, column=0, padx=10, pady=10)

        nombre_entry = tk.Entry(root)
        nombre_entry.grid(row=0, column=1, padx=10, pady=10)

        proveedor_entry = tk.Entry(root)
        proveedor_entry.grid(row=1, column=1, padx=10, pady=10)

        submit_button = tk.Button(root, text="Guardar Producto", command=guardar_producto)
        submit_button.grid(row=2, columnspan=2, pady=10)

        root.mainloop() 
    
    def consultar_productos(self):
        productos = []
        try:
            with open("Productos.txt", "r") as file:
                productos = file.readlines()
            productos = [producto.strip().split(',') for producto in productos]
        except FileNotFoundError:
            messagebox.showerror("Error", "El archivo no se encuentro.")
            return

        # Configuración de la interfaz gráfica
        root = tk.Tk()
        root.title("Consulta de Productos")

        label = tk.Label(root, text="-LISTA DE PRODUCTOS-")
        label.pack(pady=10)

        # Configuración de la tabla
        frame = tk.Frame(root)
        frame.pack(pady=7)

        tree = ttk.Treeview(frame, columns=("Clave", "Nombre", "Proveedor"), show='headings')
        tree.heading("Clave", text="Clave")
        tree.heading("Nombre", text="Nombre")
        tree.heading("Proveedor", text="Proveedor")
        tree.pack()

        for producto in productos:
            tree.insert("", "end", values=(producto[0], producto[1], producto[2]))

        root.mainloop()


    def actualizar_productos(self, productos):
        archivo = "Productos.txt"
        with open(archivo, 'w') as file:
            for producto in productos:
                file.write(f"{producto.get_clave_prod()},{producto.get_nombre()},{producto.get_proveedor()}\n")
    
    def baja_producto(self):
        def eliminar_producto():
            clave_prod = int(ID_entry.get())
            lector_de_archivo = LectorDeArchivo("Productos.txt")
            productos_string = lector_de_archivo.leer_archivo()
            productos = self.extraer_datos_producto(productos_string)

            producto_encontrado = False
            for producto in productos:
                if producto.get_clave_prod() == clave_prod:
                    productos.remove(producto)
                    producto_encontrado = True
                    break

            if producto_encontrado:
                self.actualizar_productos(productos)
                messagebox.showinfo("Éxito", f"El producto con clave {clave_prod} fue dado de baja.")
            else:
                messagebox.showerror("Error", f"No se encontró un producto con la clave {clave_prod}.")

            root.destroy()

        root = tk.Tk()
        root.title("Baja de Productos")

        tk.Label(root, text="ID del producto:").grid(row=0, column=0, padx=10, pady=10)

        ID_entry = tk.Entry(root)
        ID_entry.grid(row=0, column=1, padx=10, pady=10)

        submit_button = tk.Button(root, text="Dar de baja", command=eliminar_producto)
        submit_button.grid(row=2, columnspan=2, pady=10)

        root.mainloop()