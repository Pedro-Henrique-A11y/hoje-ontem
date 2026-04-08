salario = float(input("Digite o salário: R$ "))

if salario <= 2000:
    imposto = 0
elif salario <= 5000:
    imposto = salario * 0.10
else:
    imposto = salario * 0.20

print(f"Imposto: R$ {imposto:.2f}")
print(f"Salário líquido: R$ {salario - imposto:.2f}")