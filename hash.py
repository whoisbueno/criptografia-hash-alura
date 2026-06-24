import hashlib

texto = "minha_senha"

hash_obj = hashlib.sha256(texto.encode())
hash_hex = hash_obj.hexdigest()

print("Texto original:", texto)
print("Hash SHA-256:", hash_hex)
