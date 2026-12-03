class Caneta:


    def __init__(self, cor):
        self.cor = cor
        self.tampada = True


    def tampar(self):
        self.tampada = True


    def destampar(self):
        self.tampada = False


    def escrever(self, frase):
        if self.tampada == False:
            print(f"A caneta {self.cor.upper()} escreveu: {frase}")
        else:
            print("A caneta está tampada!")




c1 = Caneta("azul")
c1.destampar()
c1.escrever("Olá, mundo!")
