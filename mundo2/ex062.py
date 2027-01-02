a1 = float(input('Primeiro termo: '))
r = float(input('razão: '))

termo = a1
mais = 10
total = 0
i = 1

while mais != 0:
    total += mais
    while i <= total:
        print('{:<3d}-> [{:3.1f}]'.format(i, termo))
        termo += r
        i += 1
    mais = int(input('deseja mostrar mais quantos termos[0 para sair]?'))
print('script finalizado')




#bloco do ex051
"""for i in range(1, 11):
    print('termo [{}]: [{:.1f}]'.format(i, a1 + r * (i - 1)))"""

#bloco do ex052
"""resolução com o while
i = 1

while i < 10:
    print('termo [{}]: [{:.1f}]'.format(i, a1 + r * (i - 1)))
    i += 1"""

