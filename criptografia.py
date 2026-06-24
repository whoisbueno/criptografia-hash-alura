from cryptography.fernet import Fernet

# Gerar chave
key = Fernet.generate_key()
cipher = Fernet(key)

mensagem = "Olá, isso é secreto!"

# Criptografar
mensagem_criptografada = cipher.encrypt(mensagem.encode())
print("Criptografado:", mensagem_criptografada)

# Descriptografar
mensagem_original = cipher.decrypt(mensagem_criptografada).decode()
print("Original:", mensagem_original)
