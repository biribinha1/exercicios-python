a = float(input('Digite o primeiro lado do triangulo: '))
b = float(input('Digite o segundo lado do triangulo: '))
c = float(input('Digite o terceiro lado do triangulo: '))
formatriangulo = False
tipos = ['EQUILÁTERO','ISÓSCELES','ESCALENO']
tipo = -1
if a < b + c and b < a + c and c < a + b:
    formatriangulo = True

if a == b == c:
    tipo = 0
elif a == b or b == c or c == a:
    tipo = 1
else:
    tipo = 2
print('esse comprimentos formam um triangulo?', 'sim' if formatriangulo else 'nao')
print('esse triangulo é {}'.format(tipos[tipo]) if formatriangulo else '')
