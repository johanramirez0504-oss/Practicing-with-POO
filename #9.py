#9.Promedio acumulado
class Estudiante:
    def __init__(self, nombre):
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

    @property
    def cantidad_notas(self):
        return len(self.__notas)

    def __str__(self):
        return f"Estudiante: {self.nombre} | Notas: {self.cantidad_notas} | Promedio: {self.promedio():.2f}"


if __name__ == "__main__":
    est = Estudiante("Mateo Vargas")
    print(est)

    est.agregar_nota(85)
    est.agregar_nota(92)
    est.agregar_nota(78)
    print(est)

    try:
        est.agregar_nota(110)
    except ValueError as error:
        print(f"Error capturado: {error}")

    print(f"Cantidad final de notas válidas: {est.cantidad_notas}")