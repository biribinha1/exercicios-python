from random import randint
alunos = ['arthur', 'andre', 'gabriel', 'guedes']

print('o aluno sorteado foi o {}'.format(alunos[randint(0,len(alunos)-1)]))