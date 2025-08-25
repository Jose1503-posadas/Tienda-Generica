from MenuMain import MenuMain
from productos import Productos_opciones
from precios import precios_opciones
from Deptos import depto_opciones
from asignacionProd import asignaciones_opciones

class Supermercado:
    def __init__(self):
        self.menu_main = MenuMain()
    
    def productos(self):
        self.menu_prod = Productos_opciones()
        self.menu_prod.productos_menu()

    def departamentos(self):
        self.menu_depto = depto_opciones()
        self.menu_depto.depto_menu()

    def asignaciones(self):
        self.menu_asig = asignaciones_opciones()
        self.menu_asig.asignaciones_menu()
    
    def precios(self):
        self.menu_precios = precios_opciones()
        self.menu_precios.precios_menu()

    def main(self):
        while True:
            opcion = self.menu_main.mostrar_opciones()
            if opcion == 1:
                self.productos()
            elif opcion == 2:
                self.departamentos()
            elif opcion == 3:
                self.asignaciones()
            elif opcion == 4:
                self.precios()
            elif opcion == 5:
                break

# Ejemplo de uso:
if __name__ == "__main__":
    supermercado = Supermercado()
    supermercado.main()
