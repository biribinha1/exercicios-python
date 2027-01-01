valor = float(input('Qual o valor da casa? R$'))
salario = float(input('Qual é o seu salario? R$'))
anos = int(input('Quantos anos de financiamento? '))
prestacao = valor / (anos * 12)
print('para pegar uma casa de R${:.2f} a prestação será de {:.2f}'.format(valor, prestacao))
if prestacao > salario * 0.3:
    print('seu emprestimo foi negado')
else:
    print('seu emprestimo foi aprovado')
