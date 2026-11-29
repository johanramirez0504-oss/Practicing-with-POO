#20. Registro de préstamos
class Libro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.disponible = True

    def prestar(self):
        if not self.disponible:
            raise ValueError(f"El libro '{self.titulo}' no está disponible actualmente.")
        self.disponible = False

    def devolver(self):
        if self.disponible:
            raise ValueError(f"El libro '{self.titulo}' ya se encuentra en la biblioteca.")
        self.disponible = True

    def __str__(self):
        estado = "Disponible" if self.disponible else "Prestado"
        return f"'{self.titulo}' ({estado})"


class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre
        self.libros_prestados = []

    def __str__(self):
        titulos = [libro.titulo for libro in self.libros_prestados]
        return f"{self.nombre} -> Libros prestados: {titulos}"


class Biblioteca:
    def __init__(self, nombre):
        self.nombre = nombre
        self.libros = {}
        self.usuarios = {}

    def registrar_libro(self, libro):
        self.libros[libro.titulo.lower()] = libro

    def registrar_usuario(self, usuario):
        self.usuarios[usuario.nombre.lower()] = usuario

    def _buscar_libro(self, titulo):
        clave = titulo.lower()
        if clave not in self.libros:
            raise ValueError(f"El libro '{titulo}' no existe en el catálogo.")
        return self.libros[clave]

    def _buscar_usuario(self, nombre_usuario):
        clave = nombre_usuario.lower()
        if clave not in self.usuarios:
            raise ValueError(f"El usuario '{nombre_usuario}' no está registrado.")
        return self.usuarios[clave]

    def prestar(self, titulo, nombre_usuario):
        libro = self._buscar_libro(titulo)
        usuario = self._buscar_usuario(nombre_usuario)

        libro.prestar()
        usuario.libros_prestados.append(libro)
        print(f"Préstamo aprobado: '{libro.titulo}' entregado a {usuario.nombre}.")

    def recibir(self, titulo, nombre_usuario):
        libro = self._buscar_libro(titulo)
        usuario = self._buscar_usuario(nombre_usuario)

        if libro not in usuario.libros_prestados:
            raise ValueError(f"El usuario {usuario.nombre} no tiene prestado '{libro.titulo}'.")

        libro.devolver()
        usuario.libros_prestados.remove(libro)
        print(f"Devolución completada: '{libro.titulo}' devuelto por {usuario.nombre}.")


if __name__ == "__main__":
    biblio = Biblioteca("Biblioteca Nacional")
    biblio.registrar_libro(Libro("Don Quijote", "Miguel de Cervantes"))
    biblio.registrar_libro(Libro("Rayuela", "Julio Cortázar"))

    biblio.registrar_usuario(Usuario("Carla"))
    biblio.registrar_usuario(Usuario("Pedro"))

    biblio.prestar("Don Quijote", "Carla")
    print(biblio.usuarios["carla"])

    try:
        biblio.prestar("Libro Fantasma", "Carla")
    except ValueError as error:
        print(f"Error (libro inexistente): {error}")

    try:
        biblio.prestar("Rayuela", "Usuario Desconocido")
    except ValueError as error:
        print(f"Error (usuario inexistente): {error}")

    try:
        biblio.prestar("Don Quijote", "Pedro")
    except ValueError as error:
        print(f"Error (libro no disponible): {error}")

    biblio.recibir("Don Quijote", "Carla")
    print(biblio.usuarios["carla"])