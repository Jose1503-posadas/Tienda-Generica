
#productos de cada departamento
class Producto_Asignacion:
    def __init__(self, clave_prod, precio, claveDepto):
        self.clave_prod = clave_prod
        self.precio = precio
        self.claveDepto = claveDepto

    def guardar_en_archivo(self, archivo):
        exito = False
        try:
            with open(archivo, 'a') as f:
                f.write(f"{self.clave_prod},{self.precio},{self.claveDepto}\n")
                exito = True
                print(f"Departamento guardado en {archivo}: {self.clave_prod},{self.precio},{self.claveDepto}")
        except IOError as e:
            print(f"Error al guardar en el archivo: {e}")
        return exito

    def get_clave_prod(self):
        return self.clave_prod

    def set_clave_prod(self, clave_prod):
        self.clave_prod = clave_prod

    def get_precio(self):
        return self.precio

    def set_precio(self, precio):
        self.precio = precio

    def get_claveDepto(self):
        return self.claveDepto

    def set_claveDepto(self, claveDepto):
        self.claveDepto = claveDepto
