# --- SOAL 3: AES-128 CBC ---
import base64
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.backends import default_backend

key_aes = b"KunciRahasia1234"
iv = b"IVAwal1234567890" 
pt_aes = b"Pertemuan penting besok pukul 09.00 di Lab Komputer Lantai 3. Bawa modul 5 dan 6."

padder = padding.PKCS7(128).padder()
padded_data = padder.update(pt_aes) + padder.finalize()

cipher = Cipher(algorithms.AES(key_aes), modes.CBC(iv), backend=default_backend())
encryptor = cipher.encryptor()
ct_bytes = encryptor.update(padded_data) + encryptor.finalize()
ct_b64 = base64.b64encode(ct_bytes).decode('utf-8')

print("\n=== SOAL 3: AES CBC ===")
print(f"Ciphertext (Base64): {ct_b64}")

decryptor = cipher.decryptor()
pt_decrypted_padded = decryptor.update(base64.b64decode(ct_b64)) + decryptor.finalize()
unpadder = padding.PKCS7(128).unpadder()
pt_decrypted = unpadder.update(pt_decrypted_padded) + unpadder.finalize()
print(f"Hasil Dekripsi: {pt_decrypted.decode('utf-8')}")