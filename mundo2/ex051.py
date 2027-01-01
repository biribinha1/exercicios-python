a1 = float(input('Primeiro termo: '))
r = float(input('razão: '))

print('-' * 20)
print('os 10 primeiros termos da PA são: ')
print('-' * 20)

for i in range(1, 11):
    print('termo [{}]: [{:.1f}]'.format(i, a1 + r * (i - 1)))