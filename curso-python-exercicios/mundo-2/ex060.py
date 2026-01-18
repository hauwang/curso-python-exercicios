n = int(input('Digite um número: '))
fatorial = 1
contador = n

print(f'{n}! = ', end='')
while contador > 0:
    fatorial *= contador
    print(f'{contador}', end='')
    if contador > 1:
        print(' x ', end='')
    contador -= 1
print(f' = {fatorial}')
