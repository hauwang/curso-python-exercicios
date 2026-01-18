#Desenvolva um programa que leia as duas notas de um aluno, calcule e mostre a média.

nota1 = float(input('Primeira Nota: '))
nota2 = float(input('Segunda Nota: '))
r = nota1 + nota2
print('A média do aluno é: {:.2f}!'.format(float(r/2)))

