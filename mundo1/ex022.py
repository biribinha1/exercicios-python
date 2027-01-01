nome = 'Paulo de Souza Marquez'

print('todas as letras maiúsculas: {}'.format(nome.upper()))
print('todas as letras minúsculas: {}'.format(nome.lower()))
print('numeros de letras sem espaços: {}'.format(len(nome.replace(' ', ''))))
print('numero de letras do primeiro nome: {}'.format(len(nome.split()[0])))
