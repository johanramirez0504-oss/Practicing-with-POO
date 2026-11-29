#10. Curso con composición
class Estudiante:
    def __init__(self, matricula, nombre):
        self.matricula = matricula
        self.nombre = nombre

    def __str__(self):
        return f"[{self.matricula}] {self.nombre}"


class Curso:
    def __init__(self, nombre):
        self.nombre = nombre
        self.estudiantes = []

    def inscribir(self, estudiante):
        for inscrito in self.estudiantes:
            if inscrito.matricula == estudiante.matricula:
                raise ValueError(f"Ya existe un estudiante con la matrícula {estudiante.matricula}.")
        self.estudiantes.append(estudiante)

    def listar_estudiantes(self):
        if not self.estudiantes:
            print(f"El curso '{self.nombre}' no tiene estudiantes inscritos.")
            return
        print(f"Estudiantes inscritos en {self.nombre}:")
        for est in self.estudiantes:
            print(f" - {est}")


if __name__ == "__main__":
    curso_python = Curso("Python Intermedio - POO")

    est1 = Estudiante("2026-001", "Camila Herrera")
    est2 = Estudiante("2026-002", "Jorge Díaz")
    est3 = Estudiante("2026-001", "Laura Méndez")

    curso_python.inscribir(est1)
    curso_python.inscribir(est2)
    curso_python.listar_estudiantes()

    try:
        curso_python.inscribir(est3)
    except ValueError as error:
        print(f"\nError de inscripción: {error}")
