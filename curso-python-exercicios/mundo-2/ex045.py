from random import randint
from time import sleep
print('BEM VINDO AO JOKENPO')
chute = int(input('QUAL SERÁ A OPÇÃO?\n1 - PAPEL\n2 - TESOURA\n3 - PEDRA\nESCOLHA: '))
computador = randint(1, 3)
if chute not in [1, 2, 3]:
    print('VALOR INVÁLIDO!')
    exit()
print('JO')
sleep(0.75)
print('KEN')
sleep(0.75)
print('PO!!!')
sleep(0.75)
if computador == chute:
    print('EMPATE')
elif computador == 1:
    if chute == 2:
        print('Eu escolhi PAPEL. VOCÊ GANHOU!')
    elif chute == 3:
        print('Eu escolhi PAPEL, VOCÊ PERDEU!')
elif computador == 2:
    if chute == 3:
        print('Eu escolhi TESOURA, VOCÊ GANHOU!')
    elif chute == 1:
        print('Eu escolhi TESOURA, VOCÊ PERDEU!')
elif computador == 3:
    if chute == 2:
        print('Eu escolhi PEDRA, VOCÊ PERDEU!')
    elif chute == 1:
        print('Eu escolhi PEDRA, VOCÊ GANHOU!')


