d = float(input('digite a distancia da viagem em km: '))
preco = d * 0.5 if d <= 200 else d * 0.45
print('o valor da viagem em km: R${:.2f}'.format(preco))