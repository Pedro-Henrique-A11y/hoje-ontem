soma_idade = 0

for i in range(1, 31):
    idade = int(input(f"Informe a idade do aluno {i}: "))
    soma_idade += idade
    print("Soma das idade de turma: ", soma_idade)

    #-----------------------------------------------------------------------------------------------------------------

soma_idade = 0

for i in range(1, 51):
    idade = int(input(f"Informe a idade do aluno {i}: "))
    soma_idade += idade
    media = soma_idade/ 50
    print("Média das idades da turma: ", media)
    #---------------------------------------------------------------------------------------------------------------------
    
    contador = 0
    for i in range(1, 101):
        idade = int(input(f"Informe o idade do aluno {i}: "))
        if contador == 0:
            contador +=1

            print("Quantidade de aluno com 30 anos: ", contador)