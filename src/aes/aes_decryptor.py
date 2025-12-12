import time
from Crypto.Cipher import AES
import os

# KONFIGURASI
FILE_INPUT = 'output_aes_only.bin'
KEY_FILE = 'kunci_aes_telanjang.key'
FILE_RESULT = 'hasil_dekripsi_aes.txt'  # Output file teks

def main():
    print("=== [2] AES DECRYPTOR (SAVE TO TXT) ===")
    
    if not os.path.exists(FILE_INPUT) or not os.path.exists(KEY_FILE):
        print("[Error] File bin atau key tidak ditemukan.")
        return

    try:
        print(f"   > Membaca kunci dari {KEY_FILE}...")
        with open(KEY_FILE, 'rb') as f:
            aes_key = f.read()
            
        print(f"   > Membaca data terenkripsi {FILE_INPUT}...")
        with open(FILE_INPUT, 'rb') as f:
            payload = f.read()
            
        start_time = time.time()
        
        # Parsing & Decrypt
        nonce = payload[:16]
        tag = payload[16:32]
        ciphertext = payload[32:]
        
        cipher = AES.new(aes_key, AES.MODE_GCM, nonce=nonce)
        decrypted_data = cipher.decrypt_and_verify(ciphertext, tag)
        
        end_time = time.time()
        
        print(f"   > Dekripsi BERHASIL: {end_time - start_time:.4f} detik.")
        
        # SIMPAN KE FILE TXT
        isi_teks = decrypted_data.decode('utf-8')
        with open(FILE_RESULT, 'w', encoding='utf-8') as f:
            f.write(isi_teks)
            
        print(f"   > Data tersimpan di: {FILE_RESULT}")
        print("   > Silakan buka file tersebut untuk melihat isinya.")
        
    except ValueError:
        print("[GAGAL] Kunci salah atau data korup.")
    except Exception as e:
        print(f"[Error] {e}")

if __name__ == "__main__":
    main()