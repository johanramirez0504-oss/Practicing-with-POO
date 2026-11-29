#17. Empleado y tipos de contrato
class Empleado:
    def __init__(self, nombre, salario_base):
        self.nombre = nombre
        self.salario_base = salario_base

    def calcular_pago(self):
        return self.salario_base

    def __str__(self):
        return f"Empleado: {self.nombre} | Pago a recibir: RD${self.calcular_pago():.2f}"


class EmpleadoFijo(Empleado):
    def __init__(self, nombre, salario_base, bono=0.0):
        super().__init__(nombre, salario_base)
        self.bono = bono

    def calcular_pago(self):
        return self.salario_base + self.bono


class EmpleadoPorHoras(Empleado):
    def __init__(self, nombre, tarifa_hora, horas_trabajadas):
        super().__init__(nombre, salario_base=0.0)
        self.tarifa_hora = tarifa_hora
        self.horas_trabajadas = horas_trabajadas

    def calcular_pago(self):
        return self.tarifa_hora * self.horas_trabajadas


if __name__ == "__main__":
    nomina = [
        EmpleadoFijo("Ana Martínez", 45000.00, bono=5000.00),
        EmpleadoPorHoras("Carlos Ruiz", tarifa_hora=600.00, horas_trabajadas=80),
        EmpleadoFijo("Luis Gómez", 38000.00)
    ]

    for empleado in nomina:
        print(empleado)