# Fazer um Algoritmo para converter uma temperatura em graus Celsius, a ser informada pelo 
# usuário, para temperatura em graus Fahrenheit. Considerar as temperaturas como reais. Dado: 
# (ºF=32+1.8ºC). #

#temperatura

celcius = float(input("Digite a temperatura em graus Celcius: "))

fahrenheit = 32 + (1.8 * celcius)
print(f"{celcius}°C equivalem a {fahrenheit}°F")