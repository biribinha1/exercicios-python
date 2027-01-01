nome = str(input('digite seu nome completo: ')).strip()
nomeslista = nome.split()
print('primeiro nome: {}'.format(nomeslista[0]))
print('ultimo nome: {}'.format(nomeslista[len(nomeslista)-1]))