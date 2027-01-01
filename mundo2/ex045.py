from random import randint

vencedor = False
jogadada_maquina = randint(0, 2)
jogadas = ['PEDRA', 'PAPEL', 'TESOURA']
jogada = int(input('''Jogadas
[0] PEDRA
[1] PAPEL
[2] TESOURA
Qual a sua jogada? '''))

print('sua jogada: {}\njogada da máquina: {}'.format(jogadas[jogada], jogadas[jogadada_maquina]))

if jogada == jogadada_maquina:
    print('empate')
elif jogada == 2 and jogadada_maquina == 1:
    print('voce venceu')
elif jogada == 0 and jogadada_maquina == 2:
    print('voce venceu')
elif jogada == 1 and jogadada_maquina == 0:
    print('voce venceu')
else:
    print('voce perdeu')