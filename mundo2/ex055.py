maior = 0.0
menor = 10000000000000000000.0 # numero grande para comparar

for i in range(0, 5):
    p = float(input('Digite o peso da pessoa {}: '.format(i + 1)))
    if p > maior:
        maior = p
    if p < menor:
        menor = p
print('maior peso: {}'.format(maior))
print('menor peso: {}'.format(menor))