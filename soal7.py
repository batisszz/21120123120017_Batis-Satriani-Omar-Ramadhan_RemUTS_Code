# --- SOAL 7: SHA-256 & HMAC ---
import hashlib
import hmac
import json

print("\n=== SOAL 7: Hash & HMAC ===")
string_a = "Kriptografi2024"
hash_y = hashlib.sha256(string_a.encode()).hexdigest()
print(f"SHA-256: {hash_y}")

payload = json.dumps({"user": "budi", "aksi": "transfer", "nominal": 1500000}, separators=(',', ':'))
hmac_key = b"kunci_rahasia_api"
hmac_result = hmac.new(hmac_key, payload.encode(), hashlib.sha256).hexdigest()
print(f"HMAC-SHA256: {hmac_result}")

string_b = "kriptografi2024" 
hash_b = hashlib.sha256(string_b.encode()).hexdigest()

bin_y = bin(int(hash_y, 16))[2:].zfill(256)
bin_b = bin(int(hash_b, 16))[2:].zfill(256)
diff_bits = sum(1 for a, b in zip(bin_y, bin_b) if a != b)
print(f"Avalanche Effect (bit berbeda): {diff_bits} dari 256 ({diff_bits/256 * 100:.2f}%)")