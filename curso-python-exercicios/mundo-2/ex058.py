from random import randint
print('Vou pensar em um numero entre 0 e 10!')
maquina = randint(0, 10)
palpite = 0
ganhou = False
while ganhou == False:
    jogada = int(input('Em que numero eu pensei? '))
    if jogada == maquina:
        palpite += 1
        ganhou = True
    else:
        if jogada > maquina:
            palpite += 1
            print('MENOS...')
        else:
            palpite +=1
            print('MAIS...')
print(f'Você ganhou e precisou de {palpite} tentativas para ganhar.')

