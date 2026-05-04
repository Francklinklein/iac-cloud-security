from cryptography.fernet import Fernet
from pathlib import Path

# Génération de clé
key = Fernet.generate_key()

key_path = Path("../encryption/keys/master.key")
key_path.write_bytes(key)

print("Encryption key generated and stored in encryption/keys/master.key")

# Charger la clé
key = Path("../encryption/keys/master.key").read_bytes()
cipher = Fernet(key)

# Fichier source
input_file = Path("../data/raw/purchase.csv")
output_file = Path("../data/raw/purchase.csv.enc")

# Lire + chiffrer
data = input_file.read_bytes()
encrypted_data = cipher.encrypt(data)

# Sauvegarder
output_file.write_bytes(encrypted_data)

print(f"Encrypted file saved to {output_file}")