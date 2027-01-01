from datetime import date

ano = int(input('qual o ano de nascimento? '))
idade = date.today().year - ano
if idade < 18:
    print('voce deve esperar {} anos para se alistar.'.format(18 - idade))
elif idade == 18:
    print('voce deve se alistar nesse ano.')
else:
    print('seu alistamento deve ter sido feito em {}.'.format(date.today().year - (idade - 18)))