class Animal:
    def __init__(self, nome, raca):
        self.nome = nome
        self.raca = raca

    def fazer_som(self):
        return "..."

class Cachorro(Animal):
    def fazer_som(self):
        return f"{self.nome} ({self.raca}) diz: au au!"

class Gato(Animal):
    def fazer_som(self):
        s = super().fazer_som()
        return f"{self.nome} ({self.raca}): miau! ({s})"

animais = [
    Cachorro("Rex", "Pastor Alemão"),
    Gato("Yuumi", "Siamês")
]

for a in animais:
    print(a.fazer_som())