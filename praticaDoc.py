class CarrinhoDeCompras:
    def __init__(self):
        self.itens = []

    def adicionar(self, produto, qtd):
        self.itens.append((produto, qtd))

    def total(self):
        return sum(p.preco * q for p, q in self.itens)

    def remover(self, produto):
        self.itens = [(p, q) for p, q in self.itens if p != produto]
