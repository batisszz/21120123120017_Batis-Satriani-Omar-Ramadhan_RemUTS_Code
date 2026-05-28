# --- SOAL 5: RSA ---
from cryptography.hazmat.primitives.asymmetric import rsa, padding as rsa_padding
from cryptography.hazmat.primitives import hashes

private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
public_key = private_key.public_key()

message_rsa = b"Kontrak Nomor: KRP-2024-001. Nilai: Rp 50.000.000."

ciphertext_rsa = public_key.encrypt(
    message_rsa,
    rsa_padding.OAEP(
        mgf=rsa_padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

decrypted_rsa = private_key.decrypt(
    ciphertext_rsa,
    rsa_padding.OAEP(
        mgf=rsa_padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

print("\n=== SOAL 5: RSA ===")
print(f"Dekripsi RSA berhasil: {decrypted_rsa.decode('utf-8')}")

signature = private_key.sign(
    message_rsa,
    rsa_padding.PSS(
        mgf=rsa_padding.MGF1(hashes.SHA256()),
        salt_length=rsa_padding.PSS.MAX_LENGTH
    ),
    hashes.SHA256()
)

try:
    public_key.verify(
        signature,
        message_rsa,
        rsa_padding.PSS(mgf=rsa_padding.MGF1(hashes.SHA256()), salt_length=rsa_padding.PSS.MAX_LENGTH),
        hashes.SHA256()
    )
    print("Verifikasi Signature: BERHASIL (Pesan Asli)")
except Exception as e:
    print("Verifikasi Signature Gagal.")

altered_message = b"Kontrak Nomor: KRP-2024-001. Nilai: Rp 90.000.000."
try:
    public_key.verify(
        signature,
        altered_message,
        rsa_padding.PSS(mgf=rsa_padding.MGF1(hashes.SHA256()), salt_length=rsa_padding.PSS.MAX_LENGTH),
        hashes.SHA256()
    )
except Exception as e:
    print("Verifikasi Signature Pesan Diubah: GAGAL (Integritas rusak!)")