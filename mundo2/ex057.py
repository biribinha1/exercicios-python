s = ''
while s != 'm' and s != 'f':
    s = str(input('Digite seu sexo: [M/F]: ')).strip().lower()
    if s == 'm' or s == 'f':
        print('dados lidos com sucesso.')
    else:
        print('falha ao ler dados, tente novamente')