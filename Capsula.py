class Conta:
    def __init__(self, nome, saldo):
        self._nome = nome
        self._saldo = saldo
    @property
    def saldo(self):
        return self._saldo
    @saldo.setter
    def saldo(self, valor):
        if valor < 0:
            raise ValueError("Valor não pode ser menor que 0")
        self._saldo = valor
c = Conta("Dante",100)

print(c.saldo)