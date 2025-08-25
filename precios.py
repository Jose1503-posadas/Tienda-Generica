#import de biblioteca - interfaz grafica
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

#import desde otros archivos .py
from MenuPrecios import MenuPrecios
from Producto_Asignacion import Producto_Asignacion



class precios_opciones:
    def __init__(self):
        self.menu_precios = MenuPrecios()

    def precios_menu(self):
        while True:
            opcion = self.menu_precios.mostrar_opciones()
            if opcion == 1:
                self.AsignarPrecio()
            elif opcion == 2:
                self.ConsultarPreciosP()
            elif opcion == 3:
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

    def AsignarPrecio(self):
        def guardar_precioProducto():
            clave_prod = clave_prod_entry.get()
            precio = precio_entry.get()
            claveDepto = claveDepto_entry.get()

            archivo_depto = f"{claveDepto}ProductosDepto.txt"
            
            # Verificar si el producto existe en la lista general de productos
            if not self.verificar_producto(clave_prod, "Productos.txt"):
                messagebox.showerror("Error", f"El producto con la clave {clave_prod} no existe")
                root.destroy() 
                return  

            # Verificar si el departamento existe en la lista de departamentos
            if not self.verificar_departamento(claveDepto, "deptos.txt"):
                messagebox.showerror("Error", f"El departamento con la clave {claveDepto} no existe")
                root.destroy() 
                return  

            # Verificar si el producto ya está asignado al departamento
            if not self.producto_ya_asignado(clave_prod, archivo_depto):
                messagebox.showerror("Error", f"El producto con la clave {clave_prod} no está asignado al departamento {claveDepto}")
                root.destroy()
                return

            try:
                # Leer el archivo del departamento
                with open(archivo_depto, "r") as file:
                    lineas = file.readlines()

                # Bandera para saber si se actualizó el precio
                actualizado = False

                # Buscar el producto y actualizar su precio
                with open(archivo_depto, "w") as file:
                    for linea in lineas:
                        tokens_linea = linea.strip().split(",")
                        if tokens_linea[0] == clave_prod:
                            file.write(f"{clave_prod},{precio},{claveDepto}\n")
                            actualizado = True
                        else:
                            file.write(linea)
                
                if actualizado:
                    messagebox.showinfo("Éxito", f"El precio del producto {clave_prod} en el departamento {claveDepto} fue actualizado a {precio}")
                else:
                    messagebox.showerror("Error", "No se pudo actualizar el precio. El producto no fue encontrado.")
            except FileNotFoundError:
                messagebox.showerror("Error", "No se pudo encontrar el archivo del departamento")
            
            root.destroy()

        # Crear una nueva ventana
        root = tk.Tk()
        root.title("Alta de productos en departamentos")

        # Crear y colocar widgets
        tk.Label(root, text="Clave del producto:").grid(row=0, column=0, padx=10, pady=10)
        tk.Label(root, text="Precio del producto:").grid(row=1, column=0, padx=10, pady=10)
        tk.Label(root, text="Clave del departamento:").grid(row=2, column=0, padx=10, pady=10)

        clave_prod_entry = tk.Entry(root)
        clave_prod_entry.grid(row=0, column=1, padx=10, pady=10)

        precio_entry = tk.Entry(root)
        precio_entry.grid(row=1, column=1, padx=10, pady=10)

        claveDepto_entry = tk.Entry(root)
        claveDepto_entry.grid(row=2, column=1, padx=10, pady=10)

        submit_button = tk.Button(root, text="Guardar precio en departamento", command=guardar_precioProducto)
        submit_button.grid(row=3, columnspan=2, pady=10)

        root.mainloop()



    def ConsultarPreciosP(self):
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
                tree.insert("", "end", values=(producto[0], producto[1]))

        # Configuración de la interfaz gráfica
        root = tk.Tk()
        root.title("Consulta de Productos en un departamento específico")

        tk.Label(root, text="Clave del departamento:").grid(row=0, column=0, padx=10, pady=10)

        claveDepto_entry = tk.Entry(root)
        claveDepto_entry.grid(row=0, column=1, padx=10, pady=10)

        submit_button = tk.Button(root, text="Buscar productos", command=buscar_productos)
        submit_button.grid(row=1, columnspan=2, pady=10)

        label = tk.Label(root, text="-LISTA DE PRODUCTOS -")
        label.grid(row=2, columnspan=2, pady=10)

        # Configuración de la tabla
        frame = tk.Frame(root)
        frame.grid(row=2, columnspan=2, pady=7)

        tree = ttk.Treeview(frame, columns=("ClaveProducto", "precio"), show='headings')
        tree.heading("ClaveProducto", text="Clave Producto")
        tree.heading("precio", text="Precio")
        tree.pack()

        root.mainloop()