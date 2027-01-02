n = int(input('digite um numero: '))
n_copia = n
r = 1
''' da pra fazer com o factorial() mas o exercicio e de while ent usei while'''
while n != 0:
    r *= n
    n -= 1
print('o fatorial de {} é: {}'.format(n_copia,r))