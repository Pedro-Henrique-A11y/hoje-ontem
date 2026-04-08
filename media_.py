soma_notas = 0
quantidade = int(input("Informe a quantidades dos alunos da turma: "))

for i in range(1, quantidade + 1):
    nota = float(input(f"Informe a nota do alunos {i}: "))
    if nota > 5.0:
        soma_notas += nota
        print("Soma das notas maiores ou iguais a 5,0: ", soma_notas)

#-----------------------------------------------------------------------------

soma = 0 
qtd = int(input("Quantidades  de alunos: "))

for i in range(qtd):
    nota = float(input("Nota: "))
    soma += nota
    print("Soma das notas: ", soma)
    #------------------------------------------------------------------------------#

    soma = 0 
qtd1 = int(input("Quantidades  de alunos: "))

for i in range(qtd1):
    nota = float(input("Nota: "))
    soma += nota

    media = soma/ qtd1
    print("Média: ", media)
    #----------------------------------------------------------------------------#

    soma = 0 
qtd2 = int(input("Quantidades  de alunos: "))

for i in range(qtd2):
    nota = float(input("Nota: "))
    soma += nota
    if  nota >= 5:
        soma += nota
print("Soma das notas aprovado: ", soma)
#------------------------------------------------------------------------------#

soma = 0 
qtd3 = int(input("Quantidades  de alunos: "))

for i in range(qtd3):
    idade = float(input("Idade: "))
    if  nota > 25:
        soma += idade
        print("Soma das idades: ",soma)

 #------------------------------------------------------------------------------#

contador = 0
qtd = int(input("Quantidade de alunos: "))

for i in range(qtd):
    idade = int(input("Idade: "))

    if idade == 30:
        contador += 1

print("Quantidade:", contador)       