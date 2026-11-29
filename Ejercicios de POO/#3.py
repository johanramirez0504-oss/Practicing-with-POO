#3
class CuentaBancaria:
    def __init__(self, titular, saldo):
        self.titular=titular
        self.saldo=saldo
    def retirar(self, monto):
        if monto <=0:
            raise ValueError("El monto a retirar tiene que ser mayor a 0")
        if self.saldo<monto:
            raise ValueError(f"Saldo insuficiente: le faltan RD${(monto-self.saldo):.2f}")
        self.saldo-=monto
        print(f"Retiro exitoso de {monto:.2f}.")
    def depositar(self,monto):
        if monto <0:
            raise ValueError("El monto a depositar debe de ser mayor a 0")
        self.saldo+=monto
        print(f"Depósito exitoso de {monto:.2f}.")
    def ver_saldo(self):
        return f"Titular: {self.titular}. Su saldo es de {self.saldo}"
    
if __name__=="__main__":
    cuenta= CuentaBancaria("Johan Ramírez", 1000.0)

    print(cuenta.ver_saldo())
    cuenta.depositar(500)
    cuenta.retirar(1500)
    print(cuenta.ver_saldo())

    try:
        cuenta.depositar(-300)
    except ValueError as error:
        print(f"Error capturado al depositar: {error}")

    try:
        cuenta.retirar(10000)
    except ValueError as error:
        print(f"Error capturado al retirar: {error}")