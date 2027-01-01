from random import randint

n = randint(0, 5)

n_user = int(input('digite um numero entre 0 e 5: '))

print('numero escolhido pelo usuário: {}\nnumero escolhido pela maquina: {}'.format(n_user,n))
print('voce acertou!' if n_user == n else 'voce errou!')