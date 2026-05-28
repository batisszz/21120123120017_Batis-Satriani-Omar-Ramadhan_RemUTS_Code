# --- SOAL 9: IMPLEMENTASI INTEGRASI (HYBRID) ---
import os
from cryptography.hazmat.primitives.asymmetric import rsa, padding as rsa_padding
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend

print("\n=== SOAL 9: IMPLEMENTASI STUDI KASUS ===")
alice_private = rsa.generate_private_key(public_exponent=65537, key_size=2048)
alice_public = alice_private.public_key()
bob_private = rsa.generate_private_key(public_exponent=65537, key_size=2048)
bob_public = bob_private.public_key()

msg = b"Halo Bob, ini pesan rahasia dari Alice."

# --- PROSES ALICE (PENGIRIM) ---
session_key = os.urandom(16)
session_iv = os.urandom(16)
padder_9 = padding.PKCS7(128).padder()
pt_9_padded = padder_9.update(msg) + padder_9.finalize()
cipher_9 = Cipher(algorithms.AES(session_key), modes.CBC(session_iv), backend=default_backend())
enc_9 = cipher_9.encryptor()
ciphertext_9 = enc_9.update(pt_9_padded) + enc_9.finalize()

enc_session_key = bob_public.encrypt(
    session_key,
    rsa_padding.OAEP(mgf=rsa_padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None)
)

signature_9 = alice_private.sign(
    msg,
    rsa_padding.PSS(mgf=rsa_padding.MGF1(hashes.SHA256()), salt_length=rsa_padding.PSS.MAX_LENGTH),
    hashes.SHA256()
)

print("Pesan Terenkripsi dan Ditandatangani berhasil dikirim.")

# --- PROSES BOB (PENERIMA) ---
dec_session_key = bob_private.decrypt(
    enc_session_key,
    rsa_padding.OAEP(mgf=rsa_padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None)
)

cipher_dec = Cipher(algorithms.AES(dec_session_key), modes.CBC(session_iv), backend=default_backend())
dec_9 = cipher_dec.decryptor()
pt_dec_padded_9 = dec_9.update(ciphertext_9) + dec_9.finalize()
unpadder_9 = padding.PKCS7(128).unpadder()
pt_asli_9 = unpadder_9.update(pt_dec_padded_9) + unpadder_9.finalize()

try:
    alice_public.verify(
        signature_9,
        pt_asli_9,
        rsa_padding.PSS(mgf=rsa_padding.MGF1(hashes.SHA256()), salt_length=rsa_padding.PSS.MAX_LENGTH),
        hashes.SHA256()
    )
    print(f"BERHASIL! Pesan diterima dan diverifikasi: {pt_asli_9.decode()}")
except Exception as e:
    print("GAGAL verifikasi tanda tangan!")