#Lee los productos dentro del archivo
class LectorDeArchivo:
    def __init__(self, nombre_archivo):
        self.nombre_archivo = nombre_archivo

    def leer_archivo(self):
        lectura = []
        try:
            with open(self.nombre_archivo, 'r') as archivo:
                lectura = archivo.readlines()
        except Exception as e:
            print(f"Ocurrió un error: {e}")
        return [linea.strip() for linea in lectura]
