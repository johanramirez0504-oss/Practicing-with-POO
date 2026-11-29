#16. Figuras geométricas
import math


class Figura:
    def area(self):
        raise NotImplementedError("Las subclases deben implementar el método area().")


class Rectangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura

    def __str__(self):
        return f"Rectángulo ({self.base} x {self.altura})"


class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        return math.pi * (self.radio ** 2)

    def __str__(self):
        return f"Círculo (radio {self.radio})"


if __name__ == "__main__":
    figuras = [
        Rectangulo(5, 4),
        Circulo(3),
        Rectangulo(10, 2.5)
    ]

    for figura in figuras:
        print(f"{figura} -> Área: {figura.area():.2f}")

    try:
        figura_generica = Figura()
        figura_generica.area()
    except NotImplementedError as error:
        print(f"\nError esperado en clase base: {error}")