class Departamento:
    def __init__(self, clave_dep, nombre, profesor):
        self.clave_dep = clave_dep
        self.nombre = nombre
        self.profesor = profesor

    def guardar_en_archivo(self, archivo):
        exito = False
        try:
            with open(archivo, 'a') as f:
                f.write(f"{self.clave_dep},{self.nombre},{self.profesor}\n")
                exito = True
                print(f"Departamento guardado en {archivo}: {self.clave_dep},{self.nombre},{self.profesor}")
        except IOError as e:
            print(f"Error al guardar en el archivo: {e}")
        return exito

    def get_clave_dep(self):
        return self.clave_dep

    def set_clave_dep(self, clave_dep):
        self.clave_dep = clave_dep

    def get_nombre(self):
        return self.nombre

    def set_nombre(self, nombre):
        self.nombre = nombre

    def get_profesor(self):
        return self.profesor

    def set_profesor(self, profesor):
        self.profesor = profesor
