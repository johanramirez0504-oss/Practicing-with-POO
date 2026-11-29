#5. Constructor alternativo
class Persona:
    def __init__(self,nombre,edad):
        self.nombre=nombre
        self.edad=edad
    @classmethod
    def desde_texto(cls, texto):
        nombre,edad_texto=texto.split(",")
        return cls(nombre.strip(),int(edad_texto.strip()))
    def __str__(self):
        return f"Persona: {self.nombre} | edad: {self.edad} años."
if __name__=="__main__":
    p1=Persona("Johan Ramírez",18)
    print(p1)
    p2=Persona("Gabriel Durán",19)
    print(p2)