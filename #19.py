#19. Inventario con stock seguro
class Producto:
    def __init__(self, nombre, precio, existencia):
        if precio <= 0:
            raise ValueError("El precio debe ser mayor a cero.")
        if existencia < 0:
            raise ValueError("La existencia inicial no puede ser negativa.")
        self.nombre = nombre
        self.precio = precio
        self.existencia = existencia

    def __str__(self):
        return f"{self.nombre} | Precio: RD${self.precio:.2f} | Stock: {self.existencia}"


class Inventario:
    def __init__(self):
        self.productos = {}

    def agregar_producto(self, producto):
        clave = producto.nombre.lower()
        if clave in self.productos:
            self.productos[clave].existencia += producto.existencia
        else:
            self.productos[clave] = producto

    def existencias(self, nombre):
        clave = nombre.lower()
        if clave not in self.productos:
            raise ValueError(f"El producto '{nombre}' no existe en el inventario.")
        return self.productos[clave].existencia

    def vender(self, nombre, cantidad):
        if cantidad <= 0:
            raise ValueError("La cantidad a vender debe ser mayor a cero.")

        clave = nombre.lower()
        if clave not in self.productos:
            raise ValueError(f"El producto '{nombre}' no existe en el inventario.")

        producto = self.productos[clave]
        if cantidad > producto.existencia:
            raise ValueError(
                f"Stock insuficiente para '{producto.nombre}'. Disponible: {producto.existencia}."
            )

        producto.existencia -= cantidad
        total_venta = producto.precio * cantidad
        return total_venta


if __name__ == "__main__":
    inventario = Inventario()

    inventario.agregar_producto(Producto("Laptop Dell", 48000.00, 5))
    inventario.agregar_producto(Producto("Teclado Logitech", 2200.00, 12))

    print("Stock inicial de Laptop Dell:", inventario.existencias("Laptop Dell"))

    total = inventario.vender("laptop dell", 2)
    print(f"Venta realizada por RD${total:.2f}")
    print("Stock restante de Laptop Dell:", inventario.existencias("Laptop Dell"))

    try:
        inventario.vender("Teclado Logitech", 0)
    except ValueError as error:
        print(f"Error por cantidad inválida: {error}")

    try:
        inventario.vender("Laptop Dell", 10)
    except ValueError as error:
        print(f"Error por stock insuficiente: {error}")

    try:
        inventario.existencias("Monitor Samsung")
    except ValueError as error:
        print(f"Error por producto inexistente: {error}")