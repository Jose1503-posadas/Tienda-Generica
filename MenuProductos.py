from menu import Menu

class MenuProductos(Menu):
    def __init__(self):
        super().__init__()
        self.opciones = [
            "Dar de alta a un producto",
            "Consultar productos",
            "Dar de baja a un producto",
            "Regresar"
        ]
