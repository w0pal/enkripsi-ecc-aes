import time
import pandas as pd
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from ecies import encrypt as ecc_encrypt, decrypt as ecc_decrypt
from coincurve import PrivateKey 

# --- KONFIGURASI ---
# Pastikan nama file ini SAMA dengan hasil generator sebelumnya
FILE_INPUT = 'dataset_ktp_dummy.csv' 
FILE_OUTPUT_ENCRYPTED = 'data_ktp_terenkripsi.bin'

def generate_ecc_keys():
    """
    Simulasi pembuatan kunci Asimetris (ECC - secp256k1).
    """
    print("[1] Generating ECC Key Pair (secp256k1)...")
    k = PrivateKey()
    private_key_hex = k.to_hex()
    public_key_hex = k.public_key.format(compressed=False).hex()
    return private_key_hex, public_key_hex

def encrypt_data_hybrid(file_path, ecc_public_key):
    """
    Melakukan Enkripsi Hybrid & Menghitung Durasi.
    """
    # 1. Baca Data CSV
    print(f"[2] Membaca file database: {file_path}...")
    try:
        df = pd.read_csv(file_path)
    except FileNotFoundError:
        print(f"ERROR: File '{file_path}' tidak ditemukan!")
        print("Pastikan kamu sudah menjalankan script 'generate_ktp_final.py' sebelumnya.")
        exit()

    # Ubah dataframe jadi bytes
    data_bytes = df.to_csv(index=False).encode('utf-8')
    
    print("[3] Memulai proses enkripsi (AES-256 + ECC)...")
    
    # --- MULAI STOPWATCH (Hanya menghitung proses enkripsi inti) ---
    start_time = time.time() 
    
    # A. Generate Kunci AES (Session Key)
    aes_session_key = get_random_bytes(32) 
    
    # B. Enkripsi Data menggunakan AES (Mode GCM)
    cipher_aes = AES.new(aes_session_key, AES.MODE_GCM)
    ciphertext_data, tag = cipher_aes.encrypt_and_digest(data_bytes)
    
    # C. Enkripsi Kunci AES menggunakan ECC (Hybrid)
    encrypted_aes_key = ecc_encrypt(ecc_public_key, aes_session_key)
    
    # --- STOP STOPWATCH ---
    end_time = time.time() 
    
    # Format File Output
    final_payload = (
        cipher_aes.nonce + 
        tag + 
        len(encrypted_aes_key).to_bytes(4, 'big') + 
        encrypted_aes_key + 
        ciphertext_data
    )
    
    execution_time = end_time - start_time
    return final_payload, execution_time

def decrypt_data_hybrid(payload, ecc_private_key):
    """
    Simulasi Dekripsi untuk validasi.
    """
    try:
        nonce = payload[:16]
        tag = payload[16:32]
        len_key = int.from_bytes(payload[32:36], 'big')
        encrypted_aes_key = payload[36:36+len_key]
        ciphertext_data = payload[36+len_key:]
        
        # Dekripsi
        aes_session_key = ecc_decrypt(ecc_private_key, encrypted_aes_key)
        cipher_aes = AES.new(aes_session_key, AES.MODE_GCM, nonce=nonce)
        decrypted_data = cipher_aes.decrypt_and_verify(ciphertext_data, tag)
        
        return decrypted_data.decode('utf-8')
    except Exception as e:
        return f"Error: {e}"

def main():
    # Timer Total Script
    script_start = time.time()
    
    print("=== MULAI SIMULASI ENKRIPSI HYBRID (AES-ECC) ===")
    
    # 1. Persiapan Kunci
    priv_key, pub_key = generate_ecc_keys()
    
    # 2. Proses ENKRIPSI
    print("\n--- Tahap Enkripsi ---")
    encrypted_content, durasi_enkripsi = encrypt_data_hybrid(FILE_INPUT, pub_key)
    
    # Simpan file
    with open(FILE_OUTPUT_ENCRYPTED, 'wb') as f:
        f.write(encrypted_content)
        
    print(f"   > Enkripsi Selesai!")
    
    # --- BAGIAN PENTING: MENAMPILKAN DURASI ---
    print(f"   > Waktu Proses Enkripsi (Core): {durasi_enkripsi:.4f} detik")
    
    # Hitung ukuran file
    try:
        ukuran_asli = pd.read_csv(FILE_INPUT).memory_usage(deep=True).sum() / (1024 * 1024) # MB
        ukuran_enkripsi = len(encrypted_content) / (1024 * 1024) # MB
        print(f"   > Ukuran Data Asli       : {ukuran_asli:.2f} MB")
        print(f"   > Ukuran Data Terenkripsi: {ukuran_enkripsi:.2f} MB")
    except:
        pass
    
    # 3. Proses DEKRIPSI
    print("\n--- Tahap Validasi (Dekripsi) ---")
    start_decrypt = time.time()
    hasil_dekripsi = decrypt_data_hybrid(encrypted_content, priv_key)
    durasi_dekripsi = time.time() - start_decrypt
    
    if "NIK,Nama" in hasil_dekripsi[:100]: 
        print(f"   > BERHASIL! Data sukses didekripsi dalam {durasi_dekripsi:.4f} detik.")
    else:
        print(f"   > GAGAL! Error: {hasil_dekripsi}")

    script_end = time.time()
    print("\n========================================")
    print(f"Total Waktu Operasi Script: {script_end - script_start:.4f} detik")
    print("========================================")

if __name__ == "__main__":
    main()