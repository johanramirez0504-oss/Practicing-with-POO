#6. Validador reutilizable
class Persona:
    def __init__(self,nombre, edad):
        if not Persona.edad_valida(edad):
            raise ValueError("La edad debe de ser entre 1 y 120.")
        self.nombre=nombre
        self.edad=edad
    @staticmethod
    def edad_valida(edad):
        return 0<=edad<=120
    def cambiar_edad(self,nueva_edad):
        if not Persona.edad_valida(nueva_edad):
            raise ValueError("La edad debe de ser entre 1 y 120.")
        self.edad=nueva_edad 
    def __str__(self):
        return f"Persona: {self.nombre} | edad: {self.edad} años."
if __name__ == "__main__":
    print(f"¿Es 25 válida?: {Persona.edad_valida(25)}")
    print(f"¿Es -5 válida?: {Persona.edad_valida(-5)}")

    p1 = Persona("Elena", 30)
    print(p1)

    p1.cambiar_edad(31)
    print("Edad actualizada ->", p1)

    try:
        p2 = Persona("Error", 150)
    except ValueError as error:
        print(f"Error capturado al crear: {error}")

    try:
        p1.cambiar_edad(-10)
    except ValueError as error:
        print(f"Error capturado al actualizar: {error}")