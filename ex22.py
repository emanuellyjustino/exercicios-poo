class ControleRemoto:
    def __init__(self):
        self.canal = 1
        self.volume = 10
        self.ligado = True

    def mostrar(self):
        print(self.canal, self.volume, self.ligado)


c1 = ControleRemoto()
c1.mostrar()