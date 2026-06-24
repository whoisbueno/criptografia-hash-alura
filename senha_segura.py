import hashlib

def gerar_hash(senha):
    return hashlib.sha256(senha.encode()).hexdigest()

# Cadastro
senha = input("Crie uma senha: ")
senha_hash = gerar_hash(senha)

print("Senha armazenada com segurança!")

# Login
tentativa = input("Digite a senha para login: ")

if gerar_hash(tentativa) == senha_hash:
    print("Acesso permitido!")
else:
    print("Senha incorreta!")
