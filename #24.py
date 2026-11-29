#24. Mini proyecto: carrito de compras
class Producto:
    def __init__(self, nombre, precio, existencia):
        if precio <= 0:
            raise ValueError("El precio debe ser mayor a cero.")
        if existencia < 0:
            raise ValueError("La existencia no puede ser negativa.")
        self.nombre = nombre
        self.precio = precio
        self.existencia = existencia

    def __str__(self):
        return f"{self.nombre} (RD${self.precio:.2f})"


class Carrito:
    def __init__(self):
        self.items = {}

    def agregar_producto(self, producto, cantidad=1):
        if cantidad <= 0:
            raise ValueError("La cantidad a agregar debe ser mayor a cero.")

        clave = producto.nombre.lower()
        cantidad_actual = self.items[clave]["cantidad"] if clave in self.items else 0
        nueva_cantidad = cantidad_actual + cantidad

        if nueva_cantidad > producto.existencia:
            raise ValueError(
                f"Stock insuficiente para '{producto.nombre}'. Disponible: {producto.existencia}."
            )

        self.items[clave] = {
            "producto": producto,
            "cantidad": nueva_cantidad
        }

    def eliminar_producto(self, nombre):
        clave = nombre.lower()
        if clave not in self.items:
            raise ValueError(f"El producto '{nombre}' no se encuentra en el carrito.")
        del self.items[clave]

    def calcular_total(self):
        return sum(
            item["producto"].precio * item["cantidad"]
            for item in self.items.values()
        )

    def mostrar_resumen(self):
        print("=== Resumen del Carrito de Compras ===")
        if not self.items:
            print("El carrito está vacío.")
            return

        for item in self.items.values():
            prod = item["producto"]
            cant = item["cantidad"]
            subtotal = prod.precio * cant
            print(f"- {prod.nombre:<20} | Cant: {cant:<3} | Unit: RD${prod.precio:8.2f} | Subtotal: RD${subtotal:9.2f}")

        print("-" * 68)
        print(f"TOTAL A PAGAR: RD${self.calcular_total():.2f}")


if __name__ == "__main__":
    p_teclado = Producto("Teclado Mecánico", 3500.00, 10)
    p_mouse = Producto("Mouse Gamer", 1800.00, 5)
    p_audifonos = Producto("Audífonos USB", 2400.00, 8)

    carrito = Carrito()

    carrito.agregar_producto(p_teclado, 2)
    carrito.agregar_producto(p_mouse, 1)
    carrito.agregar_producto(p_teclado, 1)
    carrito.agregar_producto(p_audifonos, 2)

    carrito.mostrar_resumen()

    carrito.eliminar_producto("mouse gamer")
    print("\nDespués de eliminar el Mouse Gamer:")
    carrito.mostrar_resumen()

    try:
        carrito.agregar_producto(p_audifonos, 0)
    except ValueError as error:
        print(f"\nError por cantidad inválida: {error}")

    try:
        carrito.eliminar_producto("Monitor 4K")
    except ValueError as error:
        print(f"Error por producto inexistente: {error}")
