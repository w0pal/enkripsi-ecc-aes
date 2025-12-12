import time
import pandas as pd
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import os

# KONFIGURASI
FILE_INPUT = 'dataset_ktp_dummy.csv'
FILE_ENCRYPTED = 'output_aes_only.bin'
KEY_FILE = 'kunci_aes_telanjang.key' # RISIKO: Kunci tersimpan biasa

def encrypt_aes_only():
    print("--- [ENKRIPTOR AES MURNI] ---")
    
    # 1. Baca Data
    if not os.path.exists(FILE_INPUT):
        print(f"Error: {FILE_INPUT} tidak ditemukan.")
        return
    df = pd.read_csv(FILE_INPUT)
    data_bytes = df.to_csv(index=False).encode('utf-8')
    
    start_time = time.time()
    
    # 2. Generate Kunci AES (32 bytes)
    key = get_random_bytes(32)
    
    # 3. Enkripsi AES-GCM
    cipher = AES.new(key, AES.MODE_GCM)
    ciphertext, tag = cipher.encrypt_and_digest(data_bytes)
    
    end_time = time.time()
    
    # Simpan File (Nonce + Tag + Ciphertext)
    with open(FILE_ENCRYPTED, 'wb') as f:
        f.write(cipher.nonce + tag + ciphertext)
        
    # BAHAYA: Simpan kunci AES secara telanjang agar bisa didekripsi nanti
    with open(KEY_FILE, 'wb') as f:
        f.write(key)
        
    print(f"1. Enkripsi Selesai dalam {end_time - start_time:.4f} detik.")
    print(f"2. File tersimpan: {FILE_ENCRYPTED}")
    print(f"3. Kunci RAHASIA tersimpan tidak aman di: {KEY_FILE}")

def decrypt_aes_only():
    print("\n--- [DEKRYPTOR AES MURNI] ---")
    
    try:
        # 1. Baca Kunci
        with open(KEY_FILE, 'rb') as f:
            key = f.read()
            
        # 2. Baca File Terenkripsi
        with open(FILE_ENCRYPTED, 'rb') as f:
            data = f.read()
            
        nonce = data[:16]
        tag = data[16:32]
        ciphertext = data[32:]
        
        start_time = time.time()
        
        # 3. Dekripsi
        cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
        decrypted_data = cipher.decrypt_and_verify(ciphertext, tag)
        
        end_time = time.time()
        
        print(f"1. Dekripsi Berhasil dalam {end_time - start_time:.4f} detik.")
        print("2. Validasi Data: ", decrypted_data.decode('utf-8')[:50].replace('\n', ' '), "...")
        
    except Exception as e:
        print(f"Gagal Dekripsi: {e}")

if __name__ == "__main__":
    encrypt_aes_only()
    decrypt_aes_only()