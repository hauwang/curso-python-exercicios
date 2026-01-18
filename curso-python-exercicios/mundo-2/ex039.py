#faça um programa que leia o ano de naceimento de um jovem e informe de acordo com sua idade
# Se ele ainda vai se alistar ao serviço militar
# Se é a hora de se alistar.
# Se já passou do tempo de alistamento
#Seu programa também deverá mostrar quanto tempo que falta ou que passou do prazo!
from datetime import date
ano = int(input('Digite o ano de nascimento: '))
date = date.today().year
y = date - ano
if y > 18:
    print(f'Você passou do tempo de se alistar no serviço militar! Passou {y} anos do prazo')
elif y < 18:
    print(f'Você ainda não chegou no tempo de se alistar! Ainda falta {y} anos!')
else:
    print(f'Você tá no tempo certo para se alistar!')
