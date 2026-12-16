class Carro:
  def __init__(self, marca, modelo, ano, cor, preco):
    self.marca = marca
    self.modelo = modelo
    self.ano = ano
    self.cor = cor
    self.preco = preco
    self.ligado = False  

  def exibir(self):
    status = "Ligado" if self.ligado else "Desligado"
    print(
        f"Marca: {self.marca} | Modelo: {self.modelo} | Ano: {self.ano} | Cor:"
        f" {self.cor} | Preço: R$ {self.preco:,.2f} | Status: {status}"
    )

  def ligar(self):
    if not self.ligado:
      self.ligado = True
      print(f"O {self.modelo} foi ligado!")
    else:
      print(f"O {self.modelo} já está ligado.")

  def desligar(self):
    if self.ligado:
      self.ligado = False
      print(f"O {self.modelo} foi desligado.")
    else:
      print(f"O {self.modelo} já está desligado.")

  def verificar_idade(self, ano_atual=2026):
    idade = ano_atual - self.ano
    print(f"O {self.marca} {self.modelo} tem {idade} anos de uso.")


carro1 = Carro("Volkswagen", "Gol", 2022, "Branco", 58000)
carro2 = Carro("Fiat", "Uno", 2015, "Prata", 32000)
carro3 = Carro("Chevrolet", "Onix", 2024, "Preto", 85000)

garagem = [carro1, carro2, carro3]

carro1.ligar()
carro2.verificar_idade()

print("\n--- Lista de Carros na Garagem ---")
for carro in garagem:
  carro.exibir()