#15. Polimorfismo en movimiento
class Vehiculo:
    def __init__(self, marca, cantidad_ruedas):
        self.marca = marca
        self.cantidad_ruedas = cantidad_ruedas

    def mover(self):
        return f"El vehículo {self.marca} se desplaza."


class Carro(Vehiculo):
    def __init__(self, marca):
        super().__init__(marca, cantidad_ruedas=4)

    def mover(self):
        return f"El carro {self.marca} avanza por la autopista sobre {self.cantidad_ruedas} ruedas."


class Moto(Vehiculo):
    def __init__(self, marca):
        super().__init__(marca, cantidad_ruedas=2)

    def mover(self):
        return f"La moto {self.marca} acelera ágilmente sobre {self.cantidad_ruedas} ruedas."


class Bicicleta(Vehiculo):
    def __init__(self, marca):
        super().__init__(marca, cantidad_ruedas=2)

    def mover(self):
        return f"La bicicleta {self.marca} avanza pedaleando por la ciclovía."


if __name__ == "__main__":
    flota = [
        Carro("Toyota"),
        Moto("Yamaha"),
        Bicicleta("Trek"),
        Carro("Hyundai")
    ]

    for vehiculo in flota:
        print(vehiculo.mover())