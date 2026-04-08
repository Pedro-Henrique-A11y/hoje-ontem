opcao = int(input("MENU\n1 - Hambúrguer (R$20)\n2 - Pizza (R$35)\n3 - Refrigerante (R$8)\nEscolha: "))

match opcao:
    case 1:
        print("Pedido: Hambúrguer | Total R$20")
    case 2:
        print("Pedido: Pizza | Total R$35")
    case 3:
        print("Pedido: Refrigerante | Total R$8")
    case _:
        print("Opção inválida.")