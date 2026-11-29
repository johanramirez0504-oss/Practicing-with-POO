#14. Uso correcto de super()
class Vehiculo:
    def __init__(self, marca, cantidad_ruedas):
        self.marca = marca
        self.cantidad_ruedas = cantidad_ruedas

    def mover(self):
        return f"El vehículo {self.marca} se está desplazando."

    def __str__(self):
        return f"{type(self).__name__} | Marca: {self.marca} | Ruedas: {self.cantidad_ruedas}"


class Carro(Vehiculo):
    def __init__(self, marca, puertas=4):
        super().__init__(marca, cantidad_ruedas=4)
        self.puertas = puertas

    def mover(self):
        return f"El carro {self.marca} ({self.puertas} puertas) rueda sobre sus {self.cantidad_ruedas} ruedas."


class Moto(Vehiculo):
    def __init__(self, marca, cilindrada=150):
        super().__init__(marca, cantidad_ruedas=2)
        self.cilindrada = cilindrada

    def mover(self):
        return f"La moto {self.marca} ({self.cilindrada}cc) avanza sobre sus {self.cantidad_ruedas} ruedas."


if __name__ == "__main__":
    carro = Carro("Honda", puertas=4)
    moto = Moto("Suzuki", cilindrada=250)

    print(carro)
    print(carro.mover())
    print()
    print(moto)
    print(moto.mover())