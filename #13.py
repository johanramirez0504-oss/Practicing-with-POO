#13. Herencia de vehículos
class Vehiculo:
    def __init__(self, marca):
        self.marca = marca

    def mover(self):
        return f"El vehículo {self.marca} se está desplazando."


class Carro(Vehiculo):
    def mover(self):
        return f"El carro {self.marca} avanza rodando por la carretera."


class Moto(Vehiculo):
    def mover(self):
        return f"La moto {self.marca} acelera ágilmente entre el tráfico."


if __name__ == "__main__":
    vehiculo_generico = Vehiculo("Genérico")
    carro = Carro("Toyota")
    moto = Moto("Yamaha")

    print(vehiculo_generico.mover())
    print(carro.mover())
    print(moto.mover())