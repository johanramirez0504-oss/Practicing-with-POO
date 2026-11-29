#2.Contador de instancias
class Producto:
    total_productos = 0

    def __init__(self, nombre, precio, existencia):
        self.nombre = nombre
        self.precio = precio
        self.existencia = existencia

        Producto.total_productos += 1

    def resumen(self):
        return f"Producto: {self.nombre} | Precio: RD${self.precio:.2f} | Existencia: {self.existencia}"


if __name__ == "__main__":
    p1 = Producto("Monitor 24''", 8500.00, 10)
    p2 = Producto("Teclado", 1500.00, 25)
    p3 = Producto("Audífonos", 2200.00, 12)

    print(p1.resumen())
    print(p2.resumen())
    print(p3.resumen())

    print(f"\nTotal de productos creados: {Producto.total_productos}")