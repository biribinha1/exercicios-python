from math import hypot
ca = float(input('qual o valor do cateto adjacente: '))
co = float(input('qual o valor do cateto oposto: '))

print('hipotenusa: {:.2f}'.format(hypot(ca, co)))