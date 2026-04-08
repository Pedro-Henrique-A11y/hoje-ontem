import math

a = int(input("Valor de A: "))
b = int(input("Valor de B: "))
c = int(input("Valor de C: "))

delta = b**2 - 4*a*c

if delta < 0 or a == 0:
    print("Não Existe Valores Reais")
else:
    x1 = (-b + math.sqrt(delta)) / (2*a)
    x2 = (-b - math.sqrt(delta)) / (2*a)

    print("X1 =", x1)
    print("X2 =", x2)