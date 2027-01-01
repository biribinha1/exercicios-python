#o enunciado q ta no titulo do video e o enunciado q esta no video em si sao diferentes

s = 0
n = 0
for i in range(1, 501,2):
    if i % 3 == 0:
        s = s + i
        n = n + 1
print('a soma dos {} numeros multiplos de 3 é {}'.format(n,s))
