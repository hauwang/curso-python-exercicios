#Crie um programa que leia quanto uma pessoa tem na carteira e mostre quantos Dólares ela pode comprar
#Considere US$1,00 = R$3.27

n = float(input('Quanto você tem na carteira para converter em dólar: '))
d = float(input('Qual a cotação do dólar: '))
print ('Você pode comprar ${} dólares'.format(n/d))
