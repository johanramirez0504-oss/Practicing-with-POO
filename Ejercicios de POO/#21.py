#21. Sistema de calificaciones
class Estudiante:
    def __init__(self, matricula, nombre):
        self.matricula = matricula
        self.nombre = nombre
        self.__notas = []

    def agregar_nota(self, nota):
        if not (0 <= nota <= 100):
            raise ValueError(f"La nota {nota} es inválida. Debe estar entre 0 y 100.")
        self.__notas.append(nota)

    def promedio(self):
        if not self.__notas:
            return 0.0
        return sum(self.__notas) / len(self.__notas)


class Asignatura:
    def __init__(self, nombre):
        self.nombre = nombre
        self.estudiantes = {}

    def inscribir(self, estudiante):
        if estudiante.matricula in self.estudiantes:
            raise ValueError(f"La matrícula {estudiante.matricula} ya está inscrita en {self.nombre}.")
        self.estudiantes[estudiante.matricula] = estudiante

    def registrar_nota(self, matricula, nota):
        if matricula not in self.estudiantes:
            raise ValueError(f"No se encontró ningún estudiante con la matrícula {matricula}.")
        self.estudiantes[matricula].agregar_nota(nota)

    def generar_reporte(self):
        print(f"=== Reporte de Calificaciones: {self.nombre} ===")
        if not self.estudiantes:
            print("No hay estudiantes inscritos.")
            return

        for est in self.estudiantes.values():
            prom = est.promedio()
            estado = "Aprobado" if prom >= 70 else "Reprobado"
            print(f"[{est.matricula}] {est.nombre:<18} | Promedio: {prom:6.2f} | Estado: {estado}")


if __name__ == "__main__":
    asignatura = Asignatura("Programación Orientada a Objetos")

    est1 = Estudiante("2026-101", "Laura Pérez")
    est2 = Estudiante("2026-102", "Carlos Méndez")
    est3 = Estudiante("2026-103", "Sofía Gómez")

    asignatura.inscribir(est1)
    asignatura.inscribir(est2)
    asignatura.inscribir(est3)

    asignatura.registrar_nota("2026-101", 85)
    asignatura.registrar_nota("2026-101", 90)

    asignatura.registrar_nota("2026-102", 65)
    asignatura.registrar_nota("2026-102", 68)

    asignatura.registrar_nota("2026-103", 70)

    asignatura.generar_reporte()

    try:
        asignatura.registrar_nota("2026-999", 95)
    except ValueError as error:
        print(f"\nError esperado (matrícula inexistente): {error}")

    try:
        asignatura.registrar_nota("2026-101", 105)
    except ValueError as error:
        print(f"Error esperado (nota inválida): {error}")