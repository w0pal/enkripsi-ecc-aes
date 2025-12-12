# Simulasi Enkripsi Hybrid AES-ECC untuk Pengamanan Data e-KTP

Repositori ini berisi implementasi kode untuk penelitian **"Mengatasi Ancaman Kebocoran Data KTP Elektronik di Indonesia Melalui Penerapan Strategi Enkripsi Hybrid"**.

Proyek ini bertujuan untuk mensimulasikan mekanisme pengamanan data kependudukan (e-KTP) menggunakan kombinasi algoritma simetris (**AES-256**) untuk efisiensi enkripsi data massal, dan algoritma asimetris (**ECC - secp256k1**) untuk keamanan pertukaran kunci.

---

## 📁 Struktur Proyek

```
enkripsi-ecc-aes/
├── src/
│   ├── e-KTP_dummy_data_generator.py   # Generator data dummy e-KTP
│   ├── check_file_encrypted.py         # Cek isi file terenkripsi
│   ├── aes/
│   │   ├── aes_encryptor.py            # Enkripsi AES murni
│   │   └── aes_decryptor.py            # Dekripsi AES murni
│   └── hybrid/
│       ├── hybrid_encrypt.py           # Enkripsi Hybrid (AES + ECC)
│       └── hybrid_decryptor.py         # Dekripsi Hybrid (AES + ECC)
├── docs/                               # Dokumentasi & screenshot
├── dataset_ktp_dummy.csv               # Dataset hasil generate
├── requirements.txt                    # Dependensi Python
└── README.md
```

---

## 🛠️ Prasyarat Sistem (Fedora Linux)

Sebelum menjalankan proyek, pastikan sistem operasi Fedora Anda memiliki dependensi Python dan _compiler_ yang dibutuhkan.

Jalankan perintah berikut di terminal untuk menginstal Python 3.12 dan _development tools_:

```bash
sudo dnf update
sudo dnf install python3.12 python3.12-devel gcc redhat-rpm-config libffi-devel openssl-devel
```

---

## ⚙️ Instalasi

### 1. Clone Repository

```bash
git clone https://github.com/w0pal/enkripsi-ecc-aes.git
cd enkripsi-ecc-aes
```

### 2. Membuat Virtual Environment

```bash
python3.12 -m venv myenv
```

### 3. Mengaktifkan Environment

```bash
source myenv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🚀 Cara Penggunaan

### Step 1: Generate Data Dummy e-KTP

Jalankan script untuk membuat 1 juta data dummy e-KTP:

```bash
cd src
python3.12 e-KTP_dummy_data_generator.py
```

**Output:**

- File `dataset_ktp_dummy.csv` akan dibuat di root folder
- Waktu eksekusi: ~29 detik untuk 1 juta data

![generate-data](/docs/generate-data.png)

**Contoh isi data yang di-generate:**

![contoh-isi-data](/docs/contoh-isi-data.png)

---

### Step 2A: Enkripsi dengan AES Murni

```bash
cd src/aes
python3.12 aes_encryptor.py
```

**Output:**

- `output_aes_only.bin` - File terenkripsi
- `kunci_aes_telanjang.key` - Kunci AES (⚠️ disimpan tanpa proteksi)

![aes-encryptor](/docs/aes_encryptor.png)

---

### Step 2B: Enkripsi dengan Hybrid (AES + ECC)

```bash
cd src/hybrid
python3.12 hybrid_encrypt.py
```

**Output:**

- `output_hybrid_secure.bin` - File terenkripsi hybrid
- `private_key_ecc.hex` - Private key ECC untuk dekripsi

![hybrid-encrypt](/docs/hybrid-encrypt.png)

---

### Step 3: Cek File Terenkripsi

Untuk membuktikan bahwa file tidak bisa dibaca tanpa kunci:

```bash
cd src
python3.12 check_file_encrypted.py
```

File terenkripsi akan menampilkan karakter hexadecimal yang tidak dapat dibaca.

![enkripsi](/docs/enkripsi.png)

---

### Step 4A: Dekripsi AES Murni

```bash
cd src/aes
python3.12 aes_decryptor.py
```

**Output:**

- `hasil_dekripsi_aes.txt` - Data hasil dekripsi

![aes-decryptor](/docs/aes_decryptor.png)

**Contoh hasil dekripsi AES:**

![contoh-dekripsi-aes](/docs/contoh_dekripsi_aes.png)

---

### Step 4B: Dekripsi Hybrid (AES + ECC)

```bash
cd src/hybrid
python3.12 hybrid_decryptor.py
```

**Output:**

- `hasil_dekripsi_hybrid.txt` - Data hasil dekripsi

![hybrid-decryptor](/docs/hybrid_decryptor.png)

**Contoh hasil dekripsi Hybrid:**

![hasil-dekripsi-hybrid](/docs/hasil_dekripsi_hybrid.png)

---

## 📊 Perbandingan Metode

| Aspek                  | AES Murni                   | Hybrid (AES + ECC)      |
| ---------------------- | --------------------------- | ----------------------- |
| **Kecepatan Enkripsi** | ~0.38 detik                 | ~0.38 detik             |
| **Kecepatan Dekripsi** | ~0.37 detik                 | ~0.51 detik             |
| **Keamanan Kunci**     | ❌ Kunci disimpan telanjang | ✅ Kunci dilindungi ECC |
| **Ukuran Output**      | ~127 MB                     | ~127 MB                 |
| **Rekomendasi**        | Tidak aman untuk produksi   | ✅ Aman untuk produksi  |

---

## 🔐 Algoritma yang Digunakan

- **AES-256-GCM**: Enkripsi simetris untuk data massal dengan mode Galois/Counter yang menyediakan enkripsi + autentikasi
- **ECC secp256k1**: Enkripsi asimetris untuk melindungi kunci AES session
- **ECIES**: Elliptic Curve Integrated Encryption Scheme untuk key wrapping

---

## Contoh hasil file

![hasil-file](/docs/hasil.png)

## 📝 Lisensi

Proyek ini dibuat untuk keperluan penelitian akademik.
