#Faça um programa que leia um número inteiro e diga se ele é ou não um número primo

um = int(input('DESCUBRA SE O NÚMERO É PRIMO: '))

if um <= 1:
    print('Não é primo')
else:
    for i in range(2, int(um ** 0.5) + 1):
        if um % i == 0:
            print('Não é primo')
            break
    else:
        print('É primo')


