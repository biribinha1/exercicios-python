a = float(input('Digite o primeiro lado do triangulo: '))
b = float(input('Digite o segundo lado do triangulo: '))
c = float(input('Digite o terceiro lado do triangulo: '))
formatriangulo = False
if a < b + c and b < a + c and c < a + b:
    formatriangulo = True

print('esse comprimentos formam um triangulo? ', 'sim' if formatriangulo else 'nao')

