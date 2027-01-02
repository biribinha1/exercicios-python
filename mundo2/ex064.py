n = 0
soma = 0
contador = 0
i = 0

while n != 999:
    soma += n
    contador += 1
    i += 1
    n = int(input('digite o numero {:<3d}: '.format(i)))
print('a soma dos numeros digitado é: {}'.format(soma))
#desconciderando o 999
print('quantidade de numeros digitados: {}'.format(contador - 1))