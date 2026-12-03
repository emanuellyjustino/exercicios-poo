class Funcionario:
    def __init__(self, nome, setor, cargo):
        self.nome = nome
        self.setor = setor
        self.cargo = cargo

    def apresentar(self):
        print("Nome:", self.nome)
        print("Setor:", self.setor)
        print("Cargo:", self.cargo)


funcionario1 = Funcionario("Maria", "Administrativo", "Auxiliar")

funcionario1.apresentar()