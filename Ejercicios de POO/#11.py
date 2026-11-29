#11. Biblioteca: libro disponible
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
            raise ValueError(f"El libro '{self.titulo}' ya está disponible en la biblioteca.")
        self.disponible = True

    def __str__(self):
        estado = "Disponible" if self.disponible else "Prestado"
        return f"'{self.titulo}' por {self.autor} [{estado}]"


if __name__ == "__main__":
    libro1 = Libro("Cien años de soledad", "Gabriel García Márquez")
    print(libro1)

    libro1.prestar()
    print("Después de prestar ->", libro1)

    try:
        libro1.prestar()
    except ValueError as error:
        print(f"Error capturado: {error}")

    libro1.devolver()
    print("Después de devolver ->", libro1)