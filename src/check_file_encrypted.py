def intip_file_terenkripsi(nama_file):
    print(f"\n=== MENGINTIP ISI FILE: {nama_file} ===")
    try:
        with open(nama_file, 'rb') as f:
            # Kita baca 200 bytes pertama saja
            konten = f.read(200)
            
        print("Tampilan Raw (Hexadecimal):")
        print(konten.hex()[:100] + "...") # Tampilkan sebagian hex
        
        print("\nTampilan Teks (Dipaksa baca sebagai string):")
        # Ini akan menampilkan karakter aneh/kotak-kotak
        print(konten) 
        print("\n[KESIMPULAN]: File tidak dapat dibaca (Unreadable) tanpa kunci.")
        
    except FileNotFoundError:
        print("File belum ada. Jalankan enkripsi dulu.")

# Panggil fungsi untuk kedua jenis file
intip_file_terenkripsi('output_aes_only.bin')
intip_file_terenkripsi('output_hybrid_secure.bin')