#1.Clase Producto
class Producto:
    def __init__(self, nombre, precio, existencia):
        self.nombre= nombre
        self.precio=precio
        self.existencia=existencia
    def resumen(self):
        return f"Producto: {self.nombre} | Precio: RD${self.precio:.2f} | Existencia: {self.existencia}"
if __name__=="__main__":
    producto_1 = Producto("Laptop", 45000.00, 5)
    producto_2 = Producto("Mouse", 850.50, 20)
    print("Estado inicial:")
    print(producto_1.resumen())
    print(producto_2.resumen())

    producto_1.existencia = 4
    producto_1.precio = 43500.00

    print("\nDespués de modificar producto_1:")
    print(producto_1.resumen())
    print(producto_2.resumen())