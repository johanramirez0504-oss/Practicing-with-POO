#23. Cuenta de ahorro
class CuentaBancaria:
    def __init__(self, titular, saldo_inicial=0.0):
        if saldo_inicial < 0:
            raise ValueError("El saldo inicial no puede ser negativo.")
        self.titular = titular
        self.saldo = saldo_inicial

    def depositar(self, monto):
        if monto <= 0:
            raise ValueError("El monto a depositar debe ser mayor a cero.")
        self.saldo += monto

    def retirar(self, monto):
        if monto <= 0:
            raise ValueError("El monto a retirar debe ser mayor a cero.")
        if monto > self.saldo:
            raise ValueError("Fondos insuficientes para realizar el retiro.")
        self.saldo -= monto

    def __str__(self):
        return f"Cuenta de {self.titular}: RD${self.saldo:.2f}"


class CuentaAhorro(CuentaBancaria):
    def __init__(self, titular, saldo_inicial, tasa_interes, saldo_minimo=1000.0):
        if saldo_inicial < saldo_minimo:
            raise ValueError(f"El saldo inicial debe ser al menos RD${saldo_minimo:.2f}.")
        if tasa_interes < 0:
            raise ValueError("La tasa de interés no puede ser negativa.")
        super().__init__(titular, saldo_inicial)
        self.tasa_interes = tasa_interes
        self.saldo_minimo = saldo_minimo

    def aplicar_interes(self):
        interes_ganado = self.saldo * self.tasa_interes
        self.depositar(interes_ganado)
        return interes_ganado

    def retirar(self, monto):
        if monto <= 0:
            raise ValueError("El monto a retirar debe ser mayor a cero.")
        if (self.saldo - monto) < self.saldo_minimo:
            raise ValueError(
                f"Retiro denegado: el saldo no puede bajar del mínimo de RD${self.saldo_minimo:.2f}."
            )
        super().retirar(monto)

    def __str__(self):
        return (
            f"Cuenta de Ahorro de {self.titular}: RD${self.saldo:.2f} "
            f"(Tasa: {self.tasa_interes * 100:.1f}%, Mínimo: RD${self.saldo_minimo:.2f})"
        )


if __name__ == "__main__":
    ahorro = CuentaAhorro("Gabriela Peña", saldo_inicial=5000.00, tasa_interes=0.05, saldo_minimo=1000.00)
    print(ahorro)

    interes = ahorro.aplicar_interes()
    print(f"Interés aplicado (RD${interes:.2f}) -> {ahorro}")

    ahorro.retirar(2000.00)
    print(f"Tras retiro válido de RD$2000 -> {ahorro}")

    try:
        ahorro.retirar(2500.00)
    except ValueError as error:
        print(f"Error capturado al retirar: {error}")