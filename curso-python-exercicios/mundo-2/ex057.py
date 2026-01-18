n = ' '
while n:
    sexo = str(input('Digite seu sexo\n M/F:')).strip().upper()
    if sexo != 'M' and sexo != 'F':
        print('Sexo invalido')
    else:
        break
print(f'Sexo {sexo} registrado com sucesso')


