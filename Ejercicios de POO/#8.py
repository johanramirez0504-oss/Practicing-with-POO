#8.Propiedad con setter
class Estudiante:
    def __init__(self, nombre, nota=0.0):
        self.nombre = nombre
        self.nota = nota

    @property
    def nota(self):
        return self._nota

    @nota.setter
    def nota(self, valor):
        if not (0 <= valor <= 100):
            raise ValueError(f"La nota {valor} es inválida. Debe estar entre 0 y 100.")
        self._nota = valor

    def __str__(self):
        return f"Estudiante: {self.nombre} | Nota: {self.nota}"


if __name__ == "__main__":
    est = Estudiante("Valeria Soto", 85.0)
    print(est)

    est.nota = 94.5
    print(f"Nueva nota leída como atributo: {est.nota}")

    try:
        est.nota = 120
    except ValueError as error:
        print(f"Error capturado al asignar: {error}")

    print("Estado final ->", est)