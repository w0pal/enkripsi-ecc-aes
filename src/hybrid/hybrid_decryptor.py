import time
from Crypto.Cipher import AES
from ecies import decrypt as ecc_decrypt
import os

# KONFIGURASI
FILE_INPUT = 'output_hybrid_secure.bin'
KEY_STORAGE = 'private_key_ecc.hex'
FILE_RESULT = 'hasil_dekripsi_hybrid.txt' # Output file teks

def main():
    print("=== HYBRID DECRYPTOR (SAVE TO TXT) ===")
    
    if not os.path.exists(FILE_INPUT) or not os.path.exists(KEY_STORAGE):
        print("[Error] File bin atau private key tidak ditemukan.")
        return

    try:
        # Baca Private Key
        with open(KEY_STORAGE, 'r') as f:
            private_key_hex = f.read().strip()
        
        # Baca Encrypted Data
        with open(FILE_INPUT, 'rb') as f:
            payload = f.read()
            
        start_time = time.time()
        
        # Parsing
        nonce = payload[:16]
        tag = payload[16:32]
        len_key = int.from_bytes(payload[32:36], 'big')
        encrypted_aes_key = payload[36:36+len_key]
        ciphertext_data = payload[36+len_key:]
        
        # Dekripsi Hybrid
        aes_session_key = ecc_decrypt(private_key_hex, encrypted_aes_key)
        cipher_aes = AES.new(aes_session_key, AES.MODE_GCM, nonce=nonce)
        decrypted_data = cipher_aes.decrypt_and_verify(ciphertext_data, tag)
        
        end_time = time.time()
        
        print(f"[Sukses] Dekripsi Hybrid Selesai: {end_time - start_time:.4f} detik")
        
        # SIMPAN KE FILE TXT
        isi_teks = decrypted_data.decode('utf-8')
        with open(FILE_RESULT, 'w', encoding='utf-8') as f:
            f.write(isi_teks)
            
        print(f"[Info] Data asli tersimpan di: {FILE_RESULT}")
        
    except Exception as e:
        print(f"[Gagal] {e}")

if __name__ == "__main__":
    main()