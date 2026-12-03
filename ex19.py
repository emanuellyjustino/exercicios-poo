class Livro:
    def __init__(self, nome, paginas):
        self.nome = nome
        self.paginas = paginas
        self.lido = False

    def ler(self):
        self.lido = True
        print("Livro:", self.nome)
        print("Páginas:", self.paginas)
        print("Leitura concluída!")


l1 = Livro("A Culpa é das Estrelas", 288)
l1.ler()