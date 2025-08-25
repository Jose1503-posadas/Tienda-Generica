from menu import Menu

class MenuAsignaciones(Menu):
    def __init__(self):
        super().__init__()
        self.opciones = [
            "Dar de alta a un producto en un depto",
            "Dar de baja a un producto en un depto",
            "Consulta de los productos de un departamento",
            "regresar"
        ]