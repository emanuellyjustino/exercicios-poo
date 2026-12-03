class Churrasco:
    def __init__(self, pessoas, carne_por_pessoa, preco):
        self.pessoas = pessoas
        self.carne_por_pessoa = carne_por_pessoa
        self.preco = preco

    def calcular(self):
        total_carne = self.pessoas * self.carne_por_pessoa
        custo = total_carne * self.preco
        custo_pessoa = custo / self.pessoas

        print("Total de carne:", total_carne, "kg")
        print("Custo total: R$", custo)
        print("Custo por pessoa: R$", custo_pessoa)


c1 = Churrasco(10, 0.4, 40)
c1.calcular()