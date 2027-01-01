valor = float(input('Qual o valor da compra? '))

op = int(input('''escolha uma forma de pagamento:
[1] à vista dinheiro/cheque
[2] à vista cartão
[3] 2x no cartão
[4] 3x ou mais no cartão
opção: '''))

print('valor original: {:.2f}'.format(valor))
print('valor a ser pago: ',end='')
if op == 1:
    print('{:.2f}'.format(valor - valor * 0.1),end='')
elif op == 2:
    print('{:.2f}'.format(valor - valor * 0.05),end='')
elif op == 3:
    print('{:.2f}'.format(valor),end='')
else:
    print('{:.2f}'.format(valor + valor * 0.2),end='')