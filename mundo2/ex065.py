continuar = True
op = ''
n = 0
qntd_termos = 0
soma = 0
maior = 0
menor = 0
termo_1_menor = True
i = 1
while continuar:
    qntd_termos = int(input('quantos termos deseja inserir ? '))

    while i <= qntd_termos:
        n = int(input('digite o valor do termo {:<2d}: '.format(i)))

        soma += n
        if n > maior:
            maior = n
        if n < menor or termo_1_menor:
            menor = n
            termo_1_menor = False
        i += 1

    print('media dos valores digitados: {}'.format(soma / qntd_termos))
    print('o maior valor digitado foi {}'.format(maior))
    print('o menor valor digitado foi {}'.format(menor))

    op = str(input('deseja continuar? [S/N] ')).strip().lower()
    if op == 'n':
        continuar = False
        print('saindo...')
    else:
        i = 1
        soma = 0
        maior = 0
        menor = 0
        termo_1_menor = True
