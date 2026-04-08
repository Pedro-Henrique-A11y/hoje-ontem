usuario_correto = "admin"
senha_correta = "1234"

tentativas = 0

while tentativas < 3:
    usuario = input("Usuário: ")
    senha = input("Senha: ")

    if usuario == usuario_correto and senha == senha_correta:
        print("Bem-vindo ao sistema!")
        break
    else:
        tentativas += 1
        print("Login inválido.")

if tentativas == 3:
    print("Acesso bloqueado.")