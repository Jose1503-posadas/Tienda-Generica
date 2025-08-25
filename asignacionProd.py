#import de biblioteca - interfaz grafica
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

#import desde otros archivos .py
from MenuAsignaciones import MenuAsignaciones
from Producto_Asignacion import Producto_Asignacion
from utilerias import LectorDeArchivo


class asignaciones_opciones:
    def __init__(self):
        self.menu_asignaciones = MenuAsignaciones()

    def asignaciones_menu(self):
        while True:
            opcion = self.menu_asignaciones.mostrar_opciones()
            if opcion == 1:
                self.alta_ProdEnDepto()
            elif opcion == 2:
                self.baja_ProdEnDepto()
            elif opcion == 3:
                self.consulta_productosDep()
            elif opcion == 4:
                break

    def extraer_datos_depto(self, productosAsig_string):
        prodAsignacion = []
        for linea in productosAsig_string:
            tokens_linea = linea.strip().split(",")
            if len(tokens_linea) >= 3:
                clave_prod = tokens_linea[0]
                precio = tokens_linea[1]
                claveDepto = tokens_linea[2]
                AsigP = Producto_Asignacion(clave_prod, precio, claveDepto)
                prodAsignacion.append(AsigP)
        return prodAsignacion
    

    def verificar_producto(self, clave_prod, archivo):
        try:
            with open(archivo, "r") as f:
                for linea in f:
                    tokens_linea = linea.strip().split(",")
                    if tokens_linea[0] == clave_prod:
                        return True  
            return False  
        except FileNotFoundError:
            return False  
    
    def verificar_departamento(self, claveDepto, archivo):
        try:
            with open(archivo, "r") as f:
                for linea in f:
                    tokens_linea = linea.strip().split(",")
                    if tokens_linea[0] == claveDepto:
                        return True  
            return False  
        except FileNotFoundError:
            return False  
    
    def producto_ya_asignado(self, clave_prod, archivo):
        try:
            with open(archivo, "r") as f:
                for linea in f:
                    tokens_linea = linea.strip().split(",")
                    if tokens_linea[0] == clave_prod:
                        return True
            return False
        except FileNotFoundError:
            return False

  
    def alta_ProdEnDepto(self):
        def guardar_productoenDepto():
            clave_prod = clave_prod_entry.get()
            precio = -1
            claveDepto = claveDepto_entry.get()

            prodA = Producto_Asignacion(clave_prod, precio, claveDepto)

            # Revisar si existe el producto en la lista
            if not self.verificar_producto(clave_prod, "Productos.txt"):
                messagebox.showerror("Error", f"El producto con la clave {clave_prod} no existe")
                root.destroy() 
                return  

            # Revisar si existe el departamento en la lista
            if not self.verificar_departamento(claveDepto, "deptos.txt"):
                messagebox.showerror("Error", f"El departamento con la clave {claveDepto} no existe")
                root.destroy() 
                return  
            
            # Verificar si el producto ya existe en el departamento
            if self.producto_ya_asignado(clave_prod, f"{claveDepto}ProductosDepto.txt"):
                messagebox.showerror("Error", f"El producto con la clave {clave_prod} ya está asignado al departamento {claveDepto}")
                root.destroy()
                return

            
            # Agregar al departamento específico 
            if prodA.guardar_en_archivo(f"{claveDepto}ProductosDepto.txt"):
                messagebox.showinfo("Éxito", f"El producto fue dado de alta con la clave: {clave_prod}, en el departamento:{claveDepto}")
            else:
                messagebox.showerror("Error", "El producto no fue dado de alta")
            
            root.destroy()

        # Crear una nueva ventana
        root = tk.Tk()
        root.title("Alta de productos en departamentos")

        # Crear y colocar widgets
        tk.Label(root, text="Clave del producto:").grid(row=0, column=0, padx=10, pady=10)
        tk.Label(root, text="Clave del departamento:").grid(row=1, column=0, padx=10, pady=10)

        clave_prod_entry = tk.Entry(root)
        clave_prod_entry.grid(row=0, column=1, padx=10, pady=10)

        claveDepto_entry = tk.Entry(root)
        claveDepto_entry.grid(row=1, column=1, padx=10, pady=10)

        submit_button = tk.Button(root, text="Guardar producto en departamento", command=guardar_productoenDepto)
        submit_button.grid(row=3, columnspan=2, pady=10)

        root.mainloop()

    def actualizar_productos(self, departamentos, archivo):
        with open(archivo, 'w') as file:
            for departamento in departamentos:
                file.write(f"{departamento.get_clave_prod()},{departamento.get_precio()},{departamento.get_claveDepto()}\n")
    
    def baja_ProdEnDepto(self):
        def eliminar_ProdenDepto():
            clave_prod = clave_prod_entry.get()
            claveDepto = claveDepto_entry.get()
            
            # Revisar si existe el producto en la lista
            if not self.verificar_producto(clave_prod, "Productos.txt"):
                messagebox.showerror("Error", f"El producto con la clave {clave_prod} no existe")
                root.destroy() 
                return  

            # Revisar si existe el departamento en la lista
            if not self.verificar_departamento(claveDepto, "deptos.txt"):
                messagebox.showerror("Error", f"El departamento con la clave {claveDepto} no existe")
                root.destroy() 
                return  
            
            # Verificar si el producto ya existe en el departamento
            if self.producto_ya_asignado(clave_prod, f"{claveDepto}ProductosDepto.txt"):
                lector_de_archivo = LectorDeArchivo(f"{claveDepto}ProductosDepto.txt")
                departamentos_string = lector_de_archivo.leer_archivo()
                productos = self.extraer_datos_depto(departamentos_string)

                for departamento in productos:
                    if  departamento.get_clave_prod() == clave_prod:
                        productos.remove(departamento)
                        break

                self.actualizar_productos(productos,f"{claveDepto}ProductosDepto.txt")
                messagebox.showinfo("Éxito", f"El producto {clave_prod} fue dado de baja.")
            else:
                messagebox.showerror("Error", f"No se encontró el producto con la clave {clave_prod} en el departamento {claveDepto}.")

            root.destroy()

        root = tk.Tk()
        root.title("Baja de productos en Departamentos")

        tk.Label(root, text="Clave del producto:").grid(row=0, column=0, padx=10, pady=10)
        tk.Label(root, text="Clave del departamento:").grid(row=1, column=0, padx=10, pady=10)

        clave_prod_entry = tk.Entry(root)
        clave_prod_entry.grid(row=0, column=1, padx=10, pady=10)

        claveDepto_entry = tk.Entry(root)
        claveDepto_entry.grid(row=1, column=1, padx=10, pady=10)

        submit_button = tk.Button(root, text="Dar de baja", command=eliminar_ProdenDepto)
        submit_button.grid(row=2, columnspan=2, pady=10)

        root.mainloop()


    def consulta_productosDep(self):
        def buscar_productos():
            claveDepto = claveDepto_entry.get() 
            productos = []
            try:
                with open(f"{claveDepto}ProductosDepto.txt", "r") as file:
                    productos = file.readlines()
                productos = [producto.strip().split(',') for producto in productos]
            except FileNotFoundError:
                messagebox.showerror("Error", "El archivo no se encuentra.")
                return
            
            # Limpiar el árbol de productos
            for item in tree.get_children():
                tree.delete(item)
            
            # Insertar productos en el árbol
            for producto in productos:
                tree.insert("", "end", values=(producto[0], producto[1], producto[2]))

        # Configuración de la interfaz gráfica
        root = tk.Tk()
        root.title("Consulta de Productos en un departamento específico")

        tk.Label(root, text="Clave del departamento:").grid(row=0, column=0, padx=10, pady=10)

        claveDepto_entry = tk.Entry(root)
        claveDepto_entry.grid(row=0, column=1, padx=10, pady=10)

        submit_button = tk.Button(root, text="Buscar productos", command=buscar_productos)
        submit_button.grid(row=1, columnspan=2, pady=10)

        label = tk.Label(root, text="-LISTA DE PRODUCTOS-")
        label.grid(row=2, columnspan=2, pady=10)

        # Configuración de la tabla
        frame = tk.Frame(root)
        frame.grid(row=3, columnspan=2, pady=7)

        tree = ttk.Treeview(frame, columns=("ClaveProducto", "precio", "ClaveDepto"), show='headings')
        tree.heading("ClaveProducto", text="Clave Producto")
        tree.heading("precio", text="Precio")
        tree.heading("ClaveDepto", text="Clave Depto")
        tree.pack()

        root.mainloop()
