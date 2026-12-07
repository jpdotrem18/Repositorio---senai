from datetime import date

class Produto:

  def __init__(self, nome, categoria, preco, quantidade):
    self.nome = nome
    self.categoria = categoria
    self.preco = preco
    self.quantidade = quantidade

  def exibir_informacoes(self):
    print(f"Nome: {self.nome}")
    print(f"Categoria: {self.categoria}")
    print(f"Preço: R${self.preco:.2f}")
    print(f"Quantidade: {self.quantidade}")

  def valor_total(self):
    return self.preco * self.quantidade

  def aplicar_desconto(self, percentual):
    self.preco *= 1 - percentual / 100
    print(f"Desconto aplicado! Novo preço: R${self.preco:.2f}")

  def vender(self, quantidade):
    if quantidade > self.quantidade:
      print("Estoque insuficiente!")
    else:
      self.quantidade -= quantidade
      print(
          f"Vendido {quantidade} x {self.nome}. Estoque restante:"
          f" {self.quantidade}"
      )

  def repor_quantidade(self, quantidade):
    self.quantidade += quantidade
    print(f"Novo estoque: {self.quantidade}")

class ProdutoPerecivel(Produto):

  def __init__(self, nome, categoria, preco, estoque, data_validade):
    super().__init__(nome, categoria, preco, estoque)
    self.__validade = data_validade

  def get_data_validade(self):
    return self.__validade

  def set_data_validade(self, data):
    if isinstance(data, date):
      self.__validade = data
    else:
      print("data_validade deve ser um objeto date(aaaa, mm, dd)")

  def esta_vencido(self):
    return date.today() > self.__validade

  def exibir_informacoes(self):
    super().exibir_informacoes()
    print(f"Validade: {self.__validade}")
    status = "Vencido" if self.esta_vencido() else "No prazo"
    print(f"Status: {status}")

p1 = Produto("Fubá", "Alimentos", 2.99, 20)
p2 = Produto("Caneta", "Papelaria", 1.99, 30)

p1.exibir_informacoes()
print("-" * 20)
p2.exibir_informacoes()
print("-" * 20)
p1.vender(5)
print("-" * 20)

pp1 = ProdutoPerecivel("Macarrão", "Alimentos", 5.50, 10, date(2026, 10, 20))
pp1.exibir_informacoes()

class Produto:
    def __init__(self, nome, preco):
        self.__nome = nome
        self.__preco = preco

    def get_nome(self):
        return self.__nome

    def get_preco(self):
        return self.__preco

    def exibir_detalhes(self):
        return f"Produto: {self.__nome} | Preço: R$ {self.__preco:.2f}"

class Eletronico(Produto):
    def __init__(self, nome, preco, garantia_meses):

        super().__init__(nome, preco)
        self.__garantia_meses = garantia_meses

    def get_garantia_meses(self):
        return self.__garantia_meses

    def exibir_detalhes(self):
    
        detalhes_base = super().exibir_detalhes()
        return f"{detalhes_base} | Garantia: {self.__garantia_meses} meses"

notebook = Eletronico("Notebook Dell", 4500.00, 12)
print(notebook.exibir_detalhes())
print(f"Garantia isolada: {notebook.get_garantia_meses()} meses")