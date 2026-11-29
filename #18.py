#18. Verificación de tipos
class Vehiculo:
    def __init__(self, marca):
        self.marca = marca


class Carro(Vehiculo):
    pass


class Moto(Vehiculo):
    pass


if __name__ == "__main__":
    mi_carro = Carro("Toyota")
    mi_moto = Moto("Honda")

    # Caso 1: True, porque mi_carro es una instancia directa de la clase Carro.
    print("1. isinstance(mi_carro, Carro):", isinstance(mi_carro, Carro))

    # Caso 2: True, porque Carro hereda de Vehiculo (todo carro es también un vehículo).
    print("2. isinstance(mi_carro, Vehiculo):", isinstance(mi_carro, Vehiculo))

    # Caso 3: False, porque mi_carro fue creado con Carro, no con Moto (son clases hermanas).
    print("3. isinstance(mi_carro, Moto):", isinstance(mi_carro, Moto))

    # Caso 4: True, porque la clase Moto es una subclase (hija) de la clase Vehiculo.
    print("4. issubclass(Moto, Vehiculo):", issubclass(Moto, Vehiculo))

    # Caso 5: False, porque la herencia no funciona al revés: un Vehiculo genérico no es un Carro.
    print("5. issubclass(Vehiculo, Carro):", issubclass(Vehiculo, Carro))