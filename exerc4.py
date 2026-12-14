class Conta: 
    def __init__(self, titular: str, saldo: float = 0.0):
        if saldo < 0:
            raise ValueError("Saldo inválido")
        self.__titular = titular
        self.__saldo = float(saldo)

    def get_titular(self):
        return self.__titular

    def get_saldo(self):
        return self.__saldo

    def _set_saldo(self, valor):
        self.__saldo = float(valor)

    def depositar(self, valor: float):
        if valor > 0:
            self.__saldo += valor

    def extrato(self):
        return f"Titular: {self.__titular} | Saldo: R$ {self.__saldo:.2f}"


class ContaCorrente(Conta):
    def __init__(self, titular: str, saldo: float = 0.0, limite: float = 0.0):
        super().__init__(titular, saldo)
        if limite < 0:
            raise ValueError("Limite inválido")
        self.__limite = float(limite)

    def sacar(self, valor: float) -> bool:
        if 0 < valor <= self.get_saldo() + self.__limite:
            self._set_saldo(self.get_saldo() - valor)
            return True
        return False

    def extrato(self):
        disp = self.__limite + min(0.0, self.get_saldo())
        return f"{super().extrato()} | Limite disponível: R$ {disp:.2f}"


class ContaPoupanca(Conta):
    def __init__(self, titular: str, saldo: float = 0.0, taxa_rendimento: float = 0.5):
        super().__init__(titular, saldo)
        if not (0.1 <= taxa_rendimento <= 5.0):
            raise ValueError("Taxa deve estar entre 0.1 e 5.0")
        self.__taxa_rendimento = float(taxa_rendimento)

    def render(self):
        self._set_saldo(self.get_saldo() * (1 + self.__taxa_rendimento / 100))

    def extrato(self):
        return f"{super().extrato()} | Rendimento: {self.__taxa_rendimento:.2f}%"


if __name__ == "__main__":
    cc = ContaCorrente("Rhuan", 500, 300)
    cc.sacar(750)
    print(cc.extrato())

    cp = ContaPoupanca("Pedro", 1000, 0.8)
    cp.render()
    print(cp.extrato()) 