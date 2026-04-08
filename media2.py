soma = 0
contador = 0
qtd = int(input("Quantidade de alunos: "))

for i in range(qtd):
    idade = int(input("Idade: "))

    if idade > 25 and idade < 40:
        soma += idade
        contador += 1

if contador > 0:
    media = soma / contador
    print("Média:", media)
else:
    print("Nenhum aluno encontrado")
#------------------------------------------------------------------------------------------------#

soma = 0
contador = 0
qtd = int(input("Quantidade de alunos: "))

for i in range(qtd):
    nota = int(input("Nota: "))

    if nota > 5 and nota < 7:
        soma += idade
        contador += 1

if contador > 0:
    media = soma / contador
    print("Média:", media)
else:
    print("Nenhuma nota do intervalo")    