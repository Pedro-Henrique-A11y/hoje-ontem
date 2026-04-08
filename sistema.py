nota = float(input("Digite a nota: "))

if nota < 0 or nota > 10:
    print("Nota inválida.")
elif nota >= 9:
    print("Excelente")
elif nota >= 7:
    print("Bom")
elif nota >= 5:
    print("Regular")
else:
    print("Ruim")