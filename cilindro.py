raio = float(input("Informe o cilindro: "))
altura = float(input("Informe a altura do cilindro: "))

pi = 3.14

area_base = pi * (raio  ** 2)

volume = (area_base * altura) / 3
print("Volume do cilindro: ", volume)

#----------------------------------------------------------------------------------------------------------#
raio = float(input("Informe o cone : "))
altura = float(input("Informe a altura do cone: "))

pi = 3.14

area_base = pi * (raio  ** 2) 

volume = (area_base * altura) / 3
print("Volume do cone : ", volume)
#-------------------------------------------------------------------------------------------------------------------#

raio = float(input("Informe o cilindro: "))
altura = float(input("Informe a altura do cilindro: "))

pi = 3.14

area_base = pi * (raio  ** 2)

area_lateral = 2 * pi * raio * altura
area_total = 2 * area_base + area_lateral
print("Área total do cilindro: ", area_total)
