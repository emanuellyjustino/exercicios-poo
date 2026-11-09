def leiaInt(msg):
    while True:
        try:
            n = int(input(msg))
            return n
        except:
            print('Digite um número inteiro!')


def leiaFloat(msg):
    while True:
        try:
            n = float(input(msg))
            return n
        except:
            print('Digite um número real!')


num = leiaInt('Digite um número inteiro: ')
real = leiaFloat('Digite um número real: ')

print('Inteiro:', num)
print('Real:', real)