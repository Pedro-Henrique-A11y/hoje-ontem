#Fazer um Algoritmo para converter um valor em horas e minutos, a ser informado pelo usuário, 
#num formato apenas em minutos.

horas = int(input("Digite as Horas: "))
minutos = int(input("Digite as minutos: "))

total_minutos = (horas * 60) + minutos
print("total em minutos: ", total_minutos)