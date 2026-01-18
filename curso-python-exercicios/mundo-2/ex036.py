#Escreva um programa para aprovar o empréstimo bancário para a compra de uma casa.
#O programa vai perguntar o valor da casa, o salário do comprador e em quantos anos ele vai pagar.
#Calcule o valor da prestação Mensal, sabendo que ela não pode exceder 30% do salário ou entçao o empréstimo será negado
from time import sleep
print('\33[31mOlá! Bem-Vindo ao Banco do Curesco')
print('\33[30m------------------------------------')
sleep(1)
renda = float(input('\33[33mQual o valor da sua renda?\nR$'))
casa = float(input('\33[33mQual o valor da casa?\nR$'))
tempo = int(input('\33[33mEm Quanto anos você vai pagar: '))
sleep(1)
print('ANALISANDO...')
sleep(1)
parcelas = tempo * 12
mensalidade = casa / parcelas
limite = renda * 0.30  # 30% da renda

if mensalidade <= limite:
    print(f'''\33[32mEMPRÉSTIMO APROVADO!\33[m
\33[35mO valor da Mensalidade vai ser \33[32mR${mensalidade:.2f}\33[m''')
else:
    print(f'''\33[35mInfelizmente seu empréstimo foi \33[31mREPROVADO!\33[m
\33[35mA prestação de R${mensalidade:.2f} ultrapassa 30% da sua renda (R${limite:.2f}).''')
