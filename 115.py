def cadastrar():
    nome = input('Nome: ')
    idade = input('Idade: ')

    arquivo = open('pessoas.txt', 'a')
    arquivo.write(nome + ';' + idade + '\n')
    arquivo.close()

    print('Pessoa cadastrada!')


def listar():
    arquivo = open('pessoas.txt', 'r')
    pessoas = arquivo.readlines()
    arquivo.close()

    for pessoa in pessoas:
        nome, idade = pessoa.strip().split(';')
        print('Nome:', nome, '- Idade:', idade)


while True:
    print('\n1 - Cadastrar pessoa')
    print('2 - Listar pessoas')

    opcao = input('Escolha uma opção: ')

    if opcao == '1':
        cadastrar()
    elif opcao == '2':
        listar()
    else:
        print('Opção inválida!')