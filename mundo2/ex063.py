n = int(input('quantos termos deseja mostar? '))

atual = 0
a1 = 0
a2 = 1
i = 1

while i <= n:
    if i == 1:
        print('{:3d}'.format(a1), end=' ')
    elif i == 2:
        print('{:3d}'.format(a2), end=' ')
    else:
        atual = a1 + a2
        print('{:3d}'.format(atual), end=' ')
        a1 = a2
        a2 = atual
    i += 1

