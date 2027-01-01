s_idade = 0
maior_idade = 0
nome_homem_mais_velho = ''
n_mulheres_jovens = 0

for i in range(0, 4):
    print('pessoa {}'.format(i + 1))
    nome = str(input('nome: '))
    idade = int(input('idade: '))
    sexo = str(input('sexo[m/f]: ')).strip().lower()

    s_idade += idade

    if sexo == 'm' and idade > maior_idade:
        nome_homem_mais_velho = nome
    if sexo == 'f' and idade < 20:
        n_mulheres_jovens += 1
print('media de idade do grupo: {}'.format(s_idade / 4))
print('nome homem mais velho: {}'.format(nome_homem_mais_velho))
print('numero de mulheres com menos de 20 anos: {}'.format(n_mulheres_jovens))

