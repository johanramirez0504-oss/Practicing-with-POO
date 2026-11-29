#22. Factory de productos
class Producto:
    def __init__(self, nombre, precio, existencia):
        if not nombre or not str(nombre).strip():
            raise ValueError("El nombre del producto no puede estar vacío.")
        if precio <= 0:
            raise ValueError("El precio debe ser mayor a cero.")
        if existencia < 0:
            raise ValueError("La existencia no puede ser negativa.")
        self.nombre = nombre.strip()
        self.precio = precio
        self.existencia = existencia

    @classmethod
    def desde_diccionario(cls, datos):
        if not isinstance(datos, dict):
            raise TypeError("Se esperaba un diccionario con los datos del producto.")

        claves_requeridas = {"nombre", "precio", "existencia"}
        claves_faltantes = claves_requeridas - datos.keys()

        if claves_faltantes:
            faltantes_texto = ", ".join(sorted(claves_faltantes))
            raise KeyError(f"Faltan las siguientes claves obligatorias: {faltantes_texto}")

        return cls(
            nombre=datos["nombre"],
            precio=datos["precio"],
            existencia=datos["existencia"]
        )

    def __str__(self):
        return f"Producto: {self.nombre} | Precio: RD${self.precio:.2f} | Existencia: {self.existencia}"


if __name__ == "__main__":
    datos_validos = {"nombre": "Monitor Curvo 27''", "precio": 14500.00, "existencia": 7}
    prod1 = Producto.desde_diccionario(datos_validos)
    print("Creado exitosamente ->", prod1)

    datos_incompletos = {"nombre": "Teclado Mecánico", "precio": 3200.00}
    try:
        prod2 = Producto.desde_diccionario(datos_incompletos)
    except KeyError as error:
        print(f"Error de claves faltantes: {error}")

    datos_precio_malo = {"nombre": "Mouse", "precio": -500, "existencia": 10}
    try:
        prod3 = Producto.desde_diccionario(datos_precio_malo)
    except ValueError as error:
        print(f"Error de validación de valor: {error}")