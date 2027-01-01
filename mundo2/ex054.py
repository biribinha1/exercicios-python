from datetime import date
a = 0
c = 0
for i in range(0, 7):
    p = int(input('Digite o ano qua pessoa {} nasceu: '.format(i + 1)))
    if date.today().year - p >= 18:
        a += 1
    else:
        c += 1
print('numero de pessoas adultas: {}'.format(a))
print('numero de pessoas nao adultas: {}'.format(c))