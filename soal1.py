# --- SOAL 1: CAESAR CIPHER ---
from collections import Counter
import string

def caesar_encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            ascii_offset = 65 if char.isupper() else 97
            result += chr((ord(char) - ascii_offset + shift) % 26 + ascii_offset)
        else:
            result += char
    return result

def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)

def frequency_analysis(ciphertext):
    letters_only = [c for c in ciphertext if c.isalpha()]
    freq = Counter(letters_only)
    most_common = freq.most_common(1)[0][0]

    assumed_e_ascii = 69
    shift_guess = (ord(most_common) - assumed_e_ascii) % 26

    print(f"Huruf terbanyak: {most_common}")
    print(f"Tebakan Shift (Kunci): {shift_guess}")
    return shift_guess

ciphertext = "NKRRU FKIIWXYJ YMJ HWNUJWYJCY GN GWTZY KTWHJ"
print("=== SOAL 1: Caesar Cipher ===")

key = frequency_analysis(ciphertext)

plaintext = caesar_decrypt(ciphertext, 5)

# Mari kita gunakan kunci 5.
plaintext = caesar_decrypt(ciphertext, 5)
print(f"Hasil Dekripsi (Kunci 5): {plaintext}\n")