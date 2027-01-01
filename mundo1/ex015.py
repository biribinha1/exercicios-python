d = int(input('quantos dias o carro foi alugado?'))
km = float(input('quantos km rodados o carro?'))
print('preço a pagar: {:.2f}'.format(60 * d + 0.15 * km))
