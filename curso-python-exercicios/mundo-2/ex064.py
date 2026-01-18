contador = 0
total = 0
num = 0
while num != 999:
    num = int(input('Digite um núemro [999 para parar]: '))
    if num != 999:
        total += num
        contador += 1
    elif num == 999:
        total += 1
        contador -= 1
    else:
        total += num
        contador += 1
print(f'Você digitou {contador} números e a soma entre eles foi de {total}.')
