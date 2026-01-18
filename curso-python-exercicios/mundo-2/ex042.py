print('Descubra se pode formar um triângulo:')
while True:
    try:
        a = float(input('Primeira reta: '))
        b = float(input('Segunda reta: '))
        c = float(input('Terceira reta: '))

        if a + b > c and a + c > b and b+c > a:
            print('Com essas retas você pode formar um triângulo!')
            if a == b == c:
                print('E esse triângulo é um Equilátero!')
            elif a != b and b != c and c != a:
                print('E esse triângulo é um Escaleno!')
            else:
                print('E esse triângulo é um Isósceles!')
        else:
            print('Com essas retas você não pode formar um triângulo!')
    except ValueError:
        print('VALOR INVÁLIDO!')
        continue
    print('LER OUTROS NÚMEROS?')
    novamento = input('S/N: ').strip().upper()
    if novamento != 'S':
        print('ATÉ LOGO!')
        break
    else:
        print('VOLTANDO...')