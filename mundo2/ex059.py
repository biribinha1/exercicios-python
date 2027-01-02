from time import sleep
op = -1
n1 = float(input("Primeiro valor: "))
n2 = float(input("Segundo valor: "))

while op != 0:
    print('''O que deseja fazer?
    [0] sair
    [1] somar
    [2] multiplicar
    [3] maior
    [4] novos numeros
    ''')
    op = int(input('opção: '))

    if op == 0:
        print('saindo...')
        sleep(1)
    elif op == 1:
        print('soma:')
        print('{:.2f} + {:.2f} = {:.2f}'.format(n1, n2, n1 + n2))
    elif op == 2:
        print('multiplicação:')
        print('{:.2f} * {:.2f} = {:.2f}'.format(n1, n2, n1 * n2))
    elif op == 3:
        print('o maior numero é: ', end='')
        if n1 > n2:
            print('{:.2f}'.format(n1))
        else:
            print('{:.2f}'.format(n2))
    elif op == 4:
        n1 = float(input('Primeiro valor: '))
        n2 = float(input('Segundo valor: '))
    else:
        print('opcao invalida')
