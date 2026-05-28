# --- SOAL 2: VIGENERE CIPHER ---
from collections import Counter

def vigenere_encrypt(text, key):
    key = key.upper()
    result = ""
    key_idx = 0
    for char in text:
        if char.isalpha():
            ascii_offset = 65 if char.isupper() else 97
            shift = ord(key[key_idx % len(key)]) - 65
            result += chr((ord(char) - ascii_offset + shift) % 26 + ascii_offset)
            key_idx += 1
        else:
            result += char
    return result

def index_of_coincidence(text):
    text = "".join([c for c in text if c.isalpha()]).upper()
    n = len(text)
    if n <= 1: return 0
    freq = Counter(text)
    ioc = sum(f * (f - 1) for f in freq.values()) / (n * (n - 1))
    return ioc

print("=== SOAL 2: Vigenere Cipher ===")

pt_vigenere = "KRIPTOGRAFI ADALAH SENI DAN ILMU MENYEMBUNYIKAN PESAN"
k_vigenere = "RAHASIA"
ct_vigenere = vigenere_encrypt(pt_vigenere, k_vigenere)
print(f"Ciphertext Vigenere: {ct_vigenere}")

ciphertext_soal1 = "NKRRU FKIIWXYJ YMJ HWNUJWYJCY GN GWTZY KTWHJ"

ioc_caesar = index_of_coincidence(ciphertext_soal1)
print(f"IoC Ciphertext Caesar (Soal 1): {ioc_caesar:.4f}")

ioc_vigenere = index_of_coincidence(ct_vigenere)
print(f"IoC Ciphertext Vigenere: {ioc_vigenere:.4f}")
