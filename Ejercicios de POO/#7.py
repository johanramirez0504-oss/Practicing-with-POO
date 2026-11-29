#7.Nota protegida
class Estudiante:
    def __init__(self,nombre, nota=0.0):
        self.nombre=nombre
        self._nota=0.0
        self.registrar_nota(nota)
    def registrar_nota(self,nota):
        if not (0<=nota<=100):
            raise ValueError("La nota debe de estar entre 0 y 100")
        self._nota=nota
    def __str__(self):
        return f"Estudiante: {self.nombre} | Nota actual: {self._nota}"
if __name__== "__main__":
    est=Estudiante("Marco")
    print(est)
    est.registrar_nota(95.5)
    print("Nota registrada:", est)

    try:
        est.registrar_nota(105)
    except ValueError as error:
        print(f"Error capturado: {error}")

    try:
        est.registrar_nota(-10)
    except ValueError as error:
        print(f"Error capturado: {error}") 