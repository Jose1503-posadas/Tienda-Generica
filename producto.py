class Producto:
    def __init__(self, clave_prod, nombre, proveedor):
        self.clave_prod = clave_prod
        self.nombre = nombre
        self.proveedor = proveedor

    def guardar_en_archivo(self, archivo):
        exito = False
        try:
            with open(archivo, 'a') as f:
                f.write(f"{self.clave_prod},{self.nombre},{self.proveedor}\n")
                exito = True
                print(f"Producto guardado en {archivo}: {self.clave_prod},{self.nombre},{self.proveedor}")
        except IOError as e:
            print(f"Error al guardar en el archivo: {e}")
        return exito

    def get_clave_prod(self):
        return self.clave_prod

    def set_clave_prod(self, clave_prod):
        self.clave_prod = clave_prod

    def get_nombre(self):
        return self.nombre

    def set_nombre(self, nombre):
        self.nombre = nombre

    def get_proveedor(self):
        return self.proveedor

    def set_proveedor(self, proveedor):
        self.proveedor = proveedor

