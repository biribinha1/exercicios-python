frase = str(input('Qual a sua frase? ')).lower().replace(' ', '')
ehpalindromo = True

for l in range(0, len(frase) // 2):
    if frase[l] != frase[len(frase) - 1 - l]:
        ehpalindromo = False
print('sua frase eh um palindromo ? {}'.format('sim 'if ehpalindromo else 'nao'))