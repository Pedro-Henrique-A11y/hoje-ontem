# Fazer um Algoritmo para calcular o valor da nova prestação com atraso. O usuário deverá 
#informar o valor da prestação atrasada e taxa de juros, que são valores reais, e também informar 
#o tempo expresso em dias, que é um valor inteiro. Dado: 
#NOVA PRESTAÇÃO = 
#PRESTAÇÃO ATUAL    + 
#PRESTAÇÃO ATUAL * TAXA * DIAS 
100

prestacao = float(input("Informe o valor da prestação: "))
taxa = float(input("Informe a taxa de juros (%): "))
dias = float(input("Informe quantidades de dias atraso: "))

nova_prestacao = prestacao + (prestacao * taxa * dias) / 100
print("Valor da nova prestação: ", nova_prestacao)



