#Escreva um programa que leia dois npumero inteiros e compare-os, mostrando na sua tela uma mensagem:
# O primeiro valor é maior
# O segundo valor é maior
#Não existe valor maior, os dois são iguais
from time import sleep
num1 = int(input('Escolha um numero inteiro: '))
num2 = int(input('Escolha outro numero inteiro: '))
print('ANALISANDO...')
sleep(1)
if num1 > num2:
    print(f'O numero {num1} é o maior número!')
elif num2 > num1:
    print(f'O número {num2} é o maior número!')
else:
    print('Não existe número maior, os dois são iguais!')
