s = float(input('digite o valor do seu salario: '))
aumento = s * 0.1 if s > 1250 else s * 0.15
print('seu salario passou de {:.2f} para {:.2f} com um aumento de {:.2f}'.format(s, s + aumento, aumento))