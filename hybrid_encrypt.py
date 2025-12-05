import time
import pandas as pd
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from ecies import encrypt as ecc_encrypt, decrypt as ecc_decrypt
from coincurve import PrivateKey # Kita pakai ini langsung, lebih stabil

# KONFIGURASI
FILE_INPUT = 'e-ktp_dummy.csv'
FILE_OUTPUT_ENCRYPTED = 'data_ktp_encrypt.bin'

def generate_ecc_keys():
    """
    Simulasi pembuatan kunci Asimetris (ECC - secp256k1).
    Menggunakan library 'coincurve' yang sudah terinstall.
    """
    print("[1] Generating ECC Key Pair (secp256k1)...")
    
    # Membuat Private Key baru
    k = PrivateKey()
    
    # Konversi ke format Hexadecimal agar bisa dibaca oleh eciespy
    private_key_hex = k.to_hex()
    
    # Membuat Public Key (Format Uncompressed agar kompatibel)
    public_key_hex = k.public_key.format(compressed=False).hex()
    
    return private_key_hex, public_key_hex

def encrypt_data_hybrid(file_path, ecc_public_key):
    """
    Melakukan Enkripsi Hybrid:
    1. Baca Data CSV.
    2. Buat Kunci AES (Session Key).
    3. Enkripsi Data dengan AES.
    4. Enkripsi Kunci AES dengan ECC Public Key.
    """
    # 1. Baca Data Dummy
    print(f"[2] Membaca file {file_path}...")
    try:
        df = pd.read_csv(file_path)
    except FileNotFoundError:
        print(f"ERROR: File {file_path} tidak ditemukan! Pastikan sudah menjalankan script generator data.")
        exit()

    # Ubah dataframe jadi bytes
    data_bytes = df.to_csv(index=False).encode('utf-8')
    
    start_time = time.time() # --- Mulai Stopwatch ---
    
    # 2. Generate Kunci AES (Symmetric Key) - 256 bit
    aes_session_key = get_random_bytes(32) 
    
    # 3. Enkripsi Data menggunakan AES (Mode GCM)
    #    Mode GCM sangat disarankan karena memiliki fitur integritas (Auth Tag)
    cipher_aes = AES.new(aes_session_key, AES.MODE_GCM)
    ciphertext_data, tag = cipher_aes.encrypt_and_digest(data_bytes)
    
    # 4. Enkripsi Kunci AES menggunakan ECC (Asymmetric Key)
    #    Kunci AES yang 32 bytes dienkripsi agar bisa dikirim aman
    encrypted_aes_key = ecc_encrypt(ecc_public_key, aes_session_key)
    
    end_time = time.time() # --- Stop Stopwatch ---
    
    # Format File Output (Binary):
    # [Nonce 16b] + [Tag 16b] + [Panjang Kunci Terenkripsi 4b] + [Kunci AES Terenkripsi] + [Data Terenkripsi]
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
    Simulasi Dekripsi untuk validasi (Membuktikan data bisa kembali).
    """
    try:
        # Parsing Payload (Memecah file binary kembali ke komponennya)
        nonce = payload[:16]
        tag = payload[16:32]
        len_key = int.from_bytes(payload[32:36], 'big')
        encrypted_aes_key = payload[36:36+len_key]
        ciphertext_data = payload[36+len_key:]
        
        # 1. Dekripsi Kunci AES (pakai ECC Private Key)
        aes_session_key = ecc_decrypt(ecc_private_key, encrypted_aes_key)
        
        # 2. Dekripsi Data (pakai AES Key hasil dekripsi tadi)
        cipher_aes = AES.new(aes_session_key, AES.MODE_GCM, nonce=nonce)
        decrypted_data = cipher_aes.decrypt_and_verify(ciphertext_data, tag)
        
        return decrypted_data.decode('utf-8')
    except Exception as e:
        return f"Gagal Dekripsi: {e}"

def main():
    print("=== MULAI SIMULASI ENKRIPSI HYBRID (AES-ECC) ===")
    
    # 1. Persiapan Kunci ECC
    priv_key, pub_key = generate_ecc_keys()
    print(f"   > Private Key: {priv_key[:10]}... (Disimpan Rahasia)")
    print(f"   > Public Key : {pub_key[:10]}... (Disebar)")
    
    # 2. Proses ENKRIPSI
    print("\n--- Tahap Enkripsi ---")
    encrypted_content, durasi = encrypt_data_hybrid(FILE_INPUT, pub_key)
    
    # Simpan hasil enkripsi ke file
    with open(FILE_OUTPUT_ENCRYPTED, 'wb') as f:
        f.write(encrypted_content)
        
    print(f"   > Enkripsi Selesai!")
    print(f"   > Waktu Proses: {durasi:.4f} detik")
    
    # Hitung ukuran file untuk laporan
    ukuran_asli = pd.read_csv(FILE_INPUT).memory_usage(deep=True).sum() / 1024
    ukuran_enkripsi = len(encrypted_content) / 1024
    print(f"   > Ukuran Data Asli: {ukuran_asli:.2f} KB")
    print(f"   > Ukuran Data Terenkripsi: {ukuran_enkripsi:.2f} KB")
    
    # 3. Proses DEKRIPSI (Validasi)
    print("\n--- Tahap Validasi (Dekripsi) ---")
    print("   > Mencoba mendekripsi kembali data...")
    hasil_dekripsi = decrypt_data_hybrid(encrypted_content, priv_key)
    
    # Cek apakah string hasil dekripsi mengandung header CSV yang benar
    if "NIK,Nama" in hasil_dekripsi[:100]: 
        print("   > BERHASIL! Data sukses didekripsi dan integritas terjaga.")
    else:
        print(f"   > GAGAL! Error: {hasil_dekripsi}")

if __name__ == "__main__":
    main()