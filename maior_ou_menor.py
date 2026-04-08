valor1 = float(input("Valor 1: "))
valor2 = float(input("Valor 2: "))

maior = max(valor1, valor2)
menor = min(valor1, valor2)

if menor != 0:
    resultado = maior / menor
    print("Resultado da divisão: ", resultado)
else:
    print("Não é possivel dividir por zero")