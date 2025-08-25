from menu import Menu

class MenuPrecios(Menu):
    def __init__(self):
        super().__init__()
        self.opciones = [
            "Asignar precio a un producto",
            "Consultar productos y precios de un Departamento",
            "Regresar"
        ]