#Escreva um programa que leia um número inteiro qualquer e peça para o usuário escolher a base de conversão:
# - 1 binário
# 2- para octal
# 3 - para hexadecimal
from time import sleep
print('\33[36mOlá, bem-vindo ao seu conversor de números!\33[m')
print('\33[34m-------------------------------------------------------')
while True:
    try:
        num = int(input('Escolha um número: '))
        conversao = int(input('''\33[30mEscolha a base de conversão:\33[m
\33[35m1 - Binário
2 - Octal
3 - Hexadecimal\n'''))
        if conversao == 1:
            print(f'\33[33mO numero \33[32m{num}\33[m\33[33m em Binário é \33[32m{bin(num)[2:]}\33[m!')

        elif conversao == 2:
            print(f'\33[33mO numero \33[32m{num}\33[m\33[33m em Octal é \33[32m{oct(num)[2:]}\33[m!')
        elif conversao == 3:
            print(f'\33[33mO numero \33[32m{num}\33[m\33[33m em Hexadecimal é \33[32m{hex(num)[2:]}\33[m!')
        else:
            print('\33[31mOpção inválida! Tente novamente!\33[m')
            continue
    except ValueError:
        print('OPÇÃO INVÁLIDA, TENTE NOVAMENTE!')
        continue

    print('VER OUTRO NÚMERO?')
    novamente = input('S/N: ').strip().upper()
    if novamente != 'S':
        print('ATÉ A PRÓXIMA!')
        break
    else:
        print('VOLTANDO...')
        sleep(1)
