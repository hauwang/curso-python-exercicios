print('*-*'*8)
print('CADASTRAMENTO DE PESSOAS')
print('*-*'*8)
cont18 = 0
homem = 0
menos20 = 0
total = 0
idade = 0

while True:
    total += 1
    idade = int(input('QUAL A SUA IDADE: '))
    sexo = ' '
    while sexo not in ('FM'):
        sexo = str(input('QUAL SEU SEXO [F/M]: ')).strip().upper()
    if idade > 18:
        cont18 += 1
    if sexo == 'M':
        homem += 1
    if sexo == 'F' and idade <= 20:
        menos20 += 1
    continuar = ' '
    while continuar not in ('SN'):
        continuar = str(input('Quer continuar?\n[S,N]: ')).strip().upper()
    if continuar == 'N':
        break



print(f'''TOTAL DE PESSOAS CADASTRADAS: {total} pessoas!
QUANTAS PESSOAS TEM MAIS DE 18 ANOS: {cont18}
QUANTOS HOMENS FORAM CADASTRADOS: {homem}
QUANTAS MULHERES TEM MENOS DE 20 ANOS: {menos20}''')
