#Faça um algoritmo que leia o salário de um funcionário e mostre seu novo salário com 15% de aumento

print('EMPRESA POWER')
salario = float(input('Qual o seu salario R$: '))
print('PARABÉNS VOCÊ FOI PROMOVIDO')
aumento = salario + (salario * 15 / 100)
print('Seu salário agora é:R${}. Parabéns!'.format(aumento))
