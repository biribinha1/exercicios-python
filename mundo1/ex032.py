from datetime import date
ano = int(input('qual o ano(coloque 0 para analisar o ano atual)? '))
ano = date.today().year if ano == 0 else ano
print('o ano {} eh bisssexto?'.format(ano), end=' ')
print('sim' if ano % 4 == 0 and ano % 100 or ano % 400 == 0 else 'nao')