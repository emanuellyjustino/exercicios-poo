class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def mostrar_preco(self):
        print("Produto:", self.nome)
        print("Preço: R$", self.preco)


p1 = Produto("Caderno", 25.00)
p1.mostrar_preco()