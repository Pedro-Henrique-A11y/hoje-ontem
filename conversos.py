valor = float(input("Digite o valor: "))

match opcao:
    case 1:
        resultado = valor * 1000
        print(f"{resultado} metros")
    case 2:
        resultado = valor * 100
        print(f"{resultado} centímetros")
    case 3:
        resultado = valor * 10
        print(f"{resultado} milímetros")
    case _:
        print("Opção inválida.")