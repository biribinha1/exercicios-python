from random import randint

n = randint(0, 10)
n_user = -1
while n_user != n:
    n_user = int(input('digite um numero entre 0 e 10: '))

    if n_user > 10 or n_user < 0:
        print('numero fora da area estipulada, tente novamente.')
        n_user = int(input('digite um numero entre 0 e 10: '))

    if n_user < n:
        print('numero escolhido é maior que o numero digitado')
    elif n_user > n:
        print('numero escolhido é menor que o numero digitado')
    else:
        print('voce acertou. O numero digitado foi {}'.format(n))

