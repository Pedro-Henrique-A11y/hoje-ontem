idade = int(input("Digite a idade: "))

if idade < 0:
    print("Idade inválida.")
elif idade <= 12:
    print("Categoria Infantil")
elif idade <= 17:
    print("Categoria Juvenil")
else:
    print("Categoria Adulto")