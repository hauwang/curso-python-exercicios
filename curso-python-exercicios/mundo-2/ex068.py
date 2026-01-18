from random import randint
print('=-'*12)
print('VAMOS JOGAR PAR OU IMPAR')
print('=-'*12)
cont = 0
while True:
    maquina = randint(1,10)
    num = int(input('Escolha um número: '))
    escolha = 0
    while escolha not in (1,2):
        escolha = int(input('[1] IMPAR\n[2] PAR\nESCOLHA: '))
    resultado = maquina + num
    print('=-'*20)
    print(f'Eu joguei {maquina} com {num} da {resultado}', end=', ')
    if resultado % 2 == 0:
        print('DEU PAR')
    else:
        print('DEU IMPAR!')
    print('=-' * 20)
    if escolha == 1:
        if resultado % 2 == 0:
            break
        else:
            cont += 1
            print('Você ganhou, vamos novamente...')
    elif escolha == 2:
        if resultado % 2 == 0:
            cont += 1
            print('Você ganhou, vamos novamente...')
        else:
            break

print(f'Você PERDEU! Quantidade de vitórias consecultivas foi: {cont}')
