import time
import pandas as pd
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from ecies import encrypt as ecc_encrypt
from coincurve import PrivateKey

# KONFIGURASI
FILE_INPUT = 'dataset_ktp_dummy.csv'
FILE_OUTPUT = 'output_hybrid_secure.bin'
KEY_STORAGE = 'private_key_ecc.hex' # Disimpan untuk decryptor

def main():
    print("=== HYBRID ENCRYPTOR (AES + ECC) ===")
    
    # A. Persiapan Kunci ECC
    # Kita generate kunci baru dan SIMPAN agar decryptor bisa pakai
    k = PrivateKey()
    private_key_hex = k.to_hex()
    public_key_hex = k.public_key.format(compressed=False).hex()
    
    with open(KEY_STORAGE, 'w') as f:
        f.write(private_key_hex)
    print(f"[Info] Private Key ECC disimpan ke '{KEY_STORAGE}' (Simulasi KeyStore)")

    # B. Baca Data
    try:
        df = pd.read_csv(FILE_INPUT)
        data_bytes = df.to_csv(index=False).encode('utf-8')
    except FileNotFoundError:
        print("File CSV tidak ditemukan.")
        return

    start_time = time.time()

    # C. Proses Enkripsi Hybrid
    # 1. Buat Kunci AES Sesi (Langsung pakai, tidak disimpan ke file)
    aes_session_key = get_random_bytes(32)
    
    # 2. Enkripsi Data (AES)
    cipher_aes = AES.new(aes_session_key, AES.MODE_GCM)
    ciphertext_data, tag = cipher_aes.encrypt_and_digest(data_bytes)
    
    # 3. Enkripsi Kunci AES (ECC)
    # Kunci AES "dibungkus" sehingga aman meski file dicuri
    encrypted_aes_key = ecc_encrypt(public_key_hex, aes_session_key)
    
    end_time = time.time()

    # D. Simpan Hasil
    final_payload = (
        cipher_aes.nonce + 
        tag + 
        len(encrypted_aes_key).to_bytes(4, 'big') + 
        encrypted_aes_key + 
        ciphertext_data
    )
    
    with open(FILE_OUTPUT, 'wb') as f:
        f.write(final_payload)
        
    print(f"[Sukses] Enkripsi Hybrid Selesai: {end_time - start_time:.4f} detik")
    print(f"[Info] File output: {FILE_OUTPUT}")

if __name__ == "__main__":
    main()