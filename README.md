# Simulasi Enkripsi Hybrid AES-ECC untuk Pengamanan Data e-KTP

Repositori ini berisi implementasi kode untuk penelitian **"Mengatasi Ancaman Kebocoran Data KTP Elektronik di Indonesia Melalui Penerapan Strategi Enkripsi Hybrid"**.

Proyek ini bertujuan untuk mensimulasikan mekanisme pengamanan data kependudukan (e-KTP) menggunakan kombinasi algoritma simetris (**AES-256**) untuk efisiensi enkripsi data massal, dan algoritma asimetris (**ECC - secp256k1**) untuk keamanan pertukaran kunci.

---

## 🛠️ Prasyarat Sistem (Fedora Linux)

Sebelum menjalankan proyek, pastikan sistem operasi Fedora Anda memiliki dependensi Python dan _compiler_ yang dibutuhkan.

Jalankan perintah berikut di terminal untuk menginstal Python 3.12 dan _development tools_:

```bash
sudo dnf update
sudo dnf install python3.12 python3.12-devel gcc redhat-rpm-config libffi-devel openssl-devel
```

# Membuat virtual environment bernama 'myenv'

python3.12 -m venv myenv

# Mengaktifkan environment

source myenv/bin/activate

![generate-data](/docs/generate-data.png)
![enkripsi](/docs/enkripsi.png)
