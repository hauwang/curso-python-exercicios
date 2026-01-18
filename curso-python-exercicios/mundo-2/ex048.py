#Faça um programa que calcule a soma entre todos os npumero impartes que são multiplos de três a que se encontram no intervalo
#de 1 até 500
print('-'*50)
print('NÚMEROS IMPARES MULTIPLOS DE 3:')
print('-'*50)
soma = 0
cont = 0
for c in range(1,501):
    if c % 3 == 0 and c % 2 != 0:
        soma += c
        cont += 1
        print(c, end=' -> ')
print(f'\nExistem {cont} números múltiplos de 3 e impares e a soma deles é: {soma}')
