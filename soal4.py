# --- SOAL 4: PBKDF2 ---
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import os

password = b"password123"
salt = os.urandom(16)

kdf = PBKDF2HMAC(
    algorithm=hashes.SHA256(),
    length=16,
    salt=salt,
    iterations=100000,
)
derived_key = kdf.derive(password)

print("\n=== SOAL 4: PBKDF2 ===")
print(f"Derived Key (Hex): {derived_key.hex()}")