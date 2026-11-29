#12. Biblioteca: usuario y préstamos
class Libro:
    def __init__(self, titulo, autor, disponible=True):
        self.titulo = titulo
        self.autor = autor
        self.disponible = disponible

    def prestar(self):
        if not self.disponible:
            raise ValueError(f"El libro '{self.titulo}' ya se encuentra prestado.")
        self.disponible = False

    def devolver(self):
        if self.disponible:
            raise ValueError(f"El libro '{self.titulo}' ya está disponible.")
        self.disponible = True

    def __str__(self):
        estado = "Disponible" if self.disponible else "Prestado"
        return f"'{self.titulo}' ({estado})"


class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre
        self.libros_prestados = []

    def tomar_prestado(self, libro):
        libro.prestar()
        self.libros_prestados.append(libro)

    def devolver_libro(self, libro):
        if libro not in self.libros_prestados:
            raise ValueError(f"{self.nombre} no tiene prestado el libro '{libro.titulo}'.")
        libro.devolver()
        self.libros_prestados.remove(libro)

    def __str__(self):
        titulos = [libro.titulo for libro in self.libros_prestados]
        return f"Usuario: {self.nombre} | Libros en su poder: {titulos}"


if __name__ == "__main__":
    libro1 = Libro("1984", "George Orwell")
    libro2 = Libro("El Principito", "Antoine de Saint-Exupéry")

    usuario1 = Usuario("Roberto")
    usuario2 = Usuario("Lucía")

    usuario1.tomar_prestado(libro1)
    print(usuario1)
    print("Estado del libro:", libro1)

    try:
        usuario2.tomar_prestado(libro1)
    except ValueError as error:
        print(f"\nError esperado: {error}")

    try:
        usuario2.devolver_libro(libro1)
    except ValueError as error:
        print(f"Error esperado: {error}")

    usuario1.devolver_libro(libro1)
    print("\nDespués de la devolución:")
    print(usuario1)
    print("Estado del libro:", libro1)