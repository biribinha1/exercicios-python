n = int(input('digite um numero inteiro: '))
ehprimo = True

for i in range(1, n):
    if i != 1 and i != n:
        if n % i == 0:
            ehprimo = False
print('{} é um numero primo? '.format(n),end='')
print('sim' if ehprimo else 'nao')