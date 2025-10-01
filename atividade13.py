# Peça ao usuário para digitar 3 notas e armazene em uma lista. Depois, calcule a média dessas notas.

nota1 = int(input("Digite a Primeira Nota : "))
nota2 = int(input("Digite a Segunda Nota : "))
nota3 = int(input("Digite a Terceira Nota : "))

NotasListas = [nota1, nota2, nota3]
media = (nota1 + nota2 + nota3)/3

print(media)