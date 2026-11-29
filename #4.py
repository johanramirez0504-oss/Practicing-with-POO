#4. Representación legible
class CuentaBancaria:
    def __init__(self, titular, saldo_inicial=0.0):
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
            raise ValueError("Fondos insuficientes.")
        self.saldo -= monto

    def __str__(self):
        return f"Cuenta de {self.titular}: RD${self.saldo:.2f}"


if __name__ == "__main__":
    cuenta = CuentaBancaria("Carlos Gómez", 10000.00)
    print(cuenta)

    cuenta.depositar(2500.00)
    print(cuenta)

    cuenta.retirar(4000.00)
    print(cuenta)
