#Faça um programa que leia algo pelo teclado e mostre na tela o seu tipo primitivo e todas as informações
#possíveis sobre ele

a = input('Digite algo: ')
print('{} é numerico? '.format(a), a.isnumeric())
print('{} é alfabético? '.format(a), a.isalpha())
print('{} é alfanumérico? '.format(a), a.isalnum())
