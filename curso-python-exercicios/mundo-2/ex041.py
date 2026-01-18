#A COnfederação Nacional de Natação precisa de um programa que leia o ano de nascimento de um atrela e mostre
#sua categoria de acordo com a idade
# Até 9 anos: MIRIM
# Até 14 anos: INFANTIL
# Até 19 anos: JUNIOR
# Até 20 anos: SÊNIOR
#ACIMA: MASTER
from datetime import date
ano = int(input('Digite o ano de nascimento do atleta: '))
anotoday = date.today().year
total = anotoday - ano

if total <=9:
    print('ATLETA ESTÁ NA CATEGORIA MIRIM!')
elif total <=14:
    print('ATLETA ESTÁ NA CATEGORIA INFANTIL!')
elif total <=19:
    print('ATLETA ESTÁ NA CATEGORIA JUNIOR!')
elif total <=20:
    print('ATLETA ESTÁ NA CATEGORIA SÊNIOR!')
else:
    print('ATLETA ESTÁ NA CATEGORIA MASTER!')

