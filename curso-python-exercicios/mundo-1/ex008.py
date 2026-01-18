#Escreva um programa que leia um valor em metros e o exiba convertido em centímetros e milímetros

n = (int(input('Quantos metros? ')))
c = n * 100
m = n * 1000
print('O valor de {}m2:\n em Centímetros: {}cm \n em Milímetros: {}mm'.format(n, c, m))
