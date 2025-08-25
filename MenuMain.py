from menu import Menu

class MenuMain(Menu):
    def __init__(self):
        super().__init__()
        self.opciones = [
            "Productos",
            "Departamentos",
            "Asignacion de productos a un Depto.",
            "Precios",
            "Salir"
        ]

