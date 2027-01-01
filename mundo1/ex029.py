v = float(input('digite a velocidade do carro: '))
multa = (v - 80) * 7 if (v > 80) else v*0
print('voce foi multado em {:.2f}!'.format(multa) if v > 80 else 'voce esta dentro do limite!')
print(multa)