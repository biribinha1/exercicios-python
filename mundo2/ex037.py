n = int(input('digite um numero inteiro qualquer: '))
op = int(input('''Escolha uma base para converter:
[1] converter para BINARIO
[2] converter para OCTAL
[3] converter para HEXADECIMAL
opção: '''))

if op == 1:
    print('{} em BINARIO: {}'.format(n, bin(n)[2:]))
elif op == 2:
    print('{} em OCTAL: {}'.format(n, oct(n)[2:]))
elif op == 3:
    print('{} em HEXADECIMAL: {}'.format(n, hex(n)[2:]))
else:
    print('opço invalida')
