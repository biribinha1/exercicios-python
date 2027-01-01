n = int(input('escolha um numero para ver a tabuada: '))

for c in range(0, 11):
    print('-'*20)
    print('{} x {} = {}' .format(n, c, n * c))
print('-'*20)
