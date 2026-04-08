valor = float(input("Valor da compra: R$ "))

if valor > 100:
    total = valor * 0.90
else:
    total = valor
    print(f"Total a pagar: R${total:.2f}")