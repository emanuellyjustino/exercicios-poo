class Gamer:
    def __init__(self, nome, nick, jogos):
        self.nome = nome
        self.nick = nick
        self.jogos = jogos

    def ficha(self):
        print(self.nome, self.nick, self.jogos)


g1 = Gamer("Manu", "manuzinha", "Minecraft")
g1.ficha()