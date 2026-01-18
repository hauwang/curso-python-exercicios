#Faça um programa que leia a largura e a altura de uma parede em metros, calcule sua area e a quantidade
# de tinta necessária para pintá-lo, sabendo que cada litro de tinta pinta uma área de 2m2.

n = float(input('Quanto de largura: '))
a = float(input('Qual a altura: '))
q = (n * a) / 2
print ('A quantidade de litros de tinta necessária para pintar a parede é {}l'.format(q))
