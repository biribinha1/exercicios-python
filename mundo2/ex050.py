s = 0
n = 0
c = 0
for i in range(0, 6):
    n = int(input('digite o numero [{}]: '.format(i + 1)))
    if n % 2 == 0:
        s += n
        c += 1
print('a soma dos [{}] numeros pares é: [{}]'.format(c,s))