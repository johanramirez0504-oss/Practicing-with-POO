#25. Reto integrador: alquiler de vehículos
class Vehiculo:
    def __init__(self, placa, marca, tarifa_base):
        if tarifa_base <= 0:
            raise ValueError("La tarifa base debe ser mayor a cero.")
        self.placa = placa.upper().strip()
        self.marca = marca
        self.tarifa_base = tarifa_base
        self.disponible = True

    def calcular_tarifa_diaria(self):
        raise NotImplementedError("Las subclases deben definir su propia tarifa diaria.")

    def __str__(self):
        estado = "Disponible" if self.disponible else "Alquilado"
        return (
            f"[{self.placa}] {type(self).__name__} {self.marca} | "
            f"Tarifa diaria: RD${self.calcular_tarifa_diaria():.2f} | {estado}"
        )


class Carro(Vehiculo):
    def __init__(self, placa, marca, tarifa_base, aire_acondicionado=True):
        super().__init__(placa, marca, tarifa_base)
        self.aire_acondicionado = aire_acondicionado

    def calcular_tarifa_diaria(self):
        recargo = 500.0 if self.aire_acondicionado else 0.0
        return self.tarifa_base + recargo


class Moto(Vehiculo):
    def __init__(self, placa, marca, tarifa_base, cilindrada):
        super().__init__(placa, marca, tarifa_base)
        self.cilindrada = cilindrada

    def calcular_tarifa_diaria(self):
        recargo = 300.0 if self.cilindrada >= 250 else 0.0
        return self.tarifa_base + recargo


class SistemaAlquiler:
    def __init__(self, nombre_agencia):
        self.nombre_agencia = nombre_agencia
        self.flota = {}

    def registrar_vehiculo(self, vehiculo):
        if vehiculo.placa in self.flota:
            raise ValueError(f"Ya existe un vehículo registrado con la placa {vehiculo.placa}.")
        self.flota[vehiculo.placa] = vehiculo

    def _obtener_vehiculo(self, placa):
        clave = placa.upper().strip()
        if clave not in self.flota:
            raise ValueError(f"No existe ningún vehículo con la placa '{placa}'.")
        return self.flota[clave]

    def alquilar(self, placa, dias):
        if dias <= 0:
            raise ValueError("La cantidad de días de alquiler debe ser mayor a cero.")

        vehiculo = self._obtener_vehiculo(placa)
        if not vehiculo.disponible:
            raise ValueError(f"El vehículo {vehiculo.placa} ya se encuentra alquilado.")

        vehiculo.disponible = False
        costo_total = vehiculo.calcular_tarifa_diaria() * dias
        return costo_total

    def devolver(self, placa):
        vehiculo = self._obtener_vehiculo(placa)
        if vehiculo.disponible:
            raise ValueError(f"El vehículo {vehiculo.placa} ya estaba disponible en la agencia.")
        vehiculo.disponible = True

    def mostrar_flota(self):
        print(f"=== Flota de {self.nombre_agencia} ===")
        for vehiculo in self.flota.values():
            print(" -", vehiculo)


if __name__ == "__main__":
    agencia = SistemaAlquiler("Rent-A-Car Caribe")

    agencia.registrar_vehiculo(Carro("A123456", "Toyota Corolla", 2500.00, aire_acondicionado=True))
    agencia.registrar_vehiculo(Carro("B987654", "Kia Picanto", 1800.00, aire_acondicionado=False))
    agencia.registrar_vehiculo(Moto("M555111", "Yamaha MT-03", 1200.00, cilindrada=321))

    agencia.mostrar_flota()

    print("\n--- Prueba 1: Alquiler válido de carro y moto ---")
    total_carro = agencia.alquilar("a123456", 3)
    total_moto = agencia.alquilar("M555111", 2)
    print(f"Total alquiler carro (3 días): RD${total_carro:.2f}")
    print(f"Total alquiler moto (2 días): RD${total_moto:.2f}")
    agencia.mostrar_flota()

    print("\n--- Prueba 2: Intento de alquilar un vehículo ya alquilado ---")
    try:
        agencia.alquilar("A123456", 2)
    except ValueError as error:
        print(f"Error esperado: {error}")

    print("\n--- Prueba 3: Devolución válida y error por devolución duplicada ---")
    agencia.devolver("A123456")
    print("Carro A123456 devuelto correctamente.")
    try:
        agencia.devolver("A123456")
    except ValueError as error:
        print(f"Error esperado: {error}")

    print("\n--- Prueba 4: Placa inexistente y días inválidos ---")
    try:
        agencia.alquilar("Z000000", 4)
    except ValueError as error:
        print(f"Error esperado (placa): {error}")

    try:
        agencia.alquilar("B987654", 0)
    except ValueError as error:
        print(f"Error esperado (días): {error}")
