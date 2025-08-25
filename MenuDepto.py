from menu import Menu

class MenuDepto(Menu):
    def __init__(self):
        super().__init__()
        self.opciones = [
            "Dar de alta a un nuevo depto",
            "Consultar los departamentos",
            "Dar de baja un departamento",
            "regresar"
        ]