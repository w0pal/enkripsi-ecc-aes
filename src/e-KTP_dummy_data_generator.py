import csv
import random
import time
from datetime import datetime, timedelta
from faker import Faker

# Inisialisasi Faker Indonesia
fake = Faker('id_ID')

# KONFIGURASI PENTING
JUMLAH_DATA = 1000000  # 1 Juta Data (Aman untuk Laptop & Valid untuk Skripsi)
NAMA_FILE = 'dataset_ktp_dummy.csv'

# DATABASE KODE WILAYAH (Lengkap Sesuai Request)
# Format: 'Kode_Prov': {'Nama_Prov': 'X', 'Kota': {'Kode_KabKota': 'Nama_KabKota'}}
DATA_WILAYAH = {
    # PULAU JAWA & BALI
    '31': {'Provinsi': 'DKI Jakarta', 'Kota': {
        '71': 'JAKARTA SELATAN', '72': 'JAKARTA TIMUR', '73': 'JAKARTA BARAT', '74': 'JAKARTA PUSAT', '75': 'JAKARTA UTARA'}},
    '32': {'Provinsi': 'Jawa Barat', 'Kota': {
        '04': 'KAB. BANDUNG', '73': 'KOTA BANDUNG', '76': 'KOTA DEPOK', '01': 'KAB. BOGOR', '71': 'KOTA BOGOR', '16': 'KAB. BEKASI', '75': 'KOTA BEKASI'}},
    '33': {'Provinsi': 'Jawa Tengah', 'Kota': {
        '74': 'KOTA SEMARANG', '72': 'KOTA SURAKARTA', '01': 'KAB. CILACAP', '02': 'KAB. BANYUMAS'}},
    '34': {'Provinsi': 'DI Yogyakarta', 'Kota': {
        '71': 'KOTA YOGYAKARTA', '04': 'KAB. SLEMAN', '02': 'KAB. BANTUL'}},
    '35': {'Provinsi': 'Jawa Timur', 'Kota': {
        '78': 'KOTA SURABAYA', '73': 'KOTA MALANG', '15': 'KAB. SIDOARJO', '07': 'KAB. MALANG'}},
    '36': {'Provinsi': 'Banten', 'Kota': {
        '71': 'KOTA TANGERANG', '74': 'KOTA TANGERANG SELATAN', '03': 'KAB. TANGERANG', '04': 'KAB. SERANG'}},
    '51': {'Provinsi': 'Bali', 'Kota': {
        '71': 'KOTA DENPASAR', '03': 'KAB. BADUNG', '05': 'KAB. BULELENG'}},

    # KALIMANTAN
    '61': {'Provinsi': 'Kalimantan Barat', 'Kota': {'71': 'KOTA PONTIANAK', '01': 'KAB. SAMBAS'}},
    '62': {'Provinsi': 'Kalimantan Tengah', 'Kota': {'71': 'KOTA PALANGKARAYA', '01': 'KAB. KOTAWARINGIN BARAT'}},
    '63': {'Provinsi': 'Kalimantan Selatan', 'Kota': {'71': 'KOTA BANJARMASIN', '72': 'KOTA BANJARBARU'}},
    '64': {'Provinsi': 'Kalimantan Timur', 'Kota': {'71': 'KOTA BALIKPAPAN', '72': 'KOTA SAMARINDA'}},
    '65': {'Provinsi': 'Kalimantan Utara', 'Kota': {'71': 'KOTA TARAKAN', '01': 'KAB. BULUNGAN'}},

    # MALUKU & PAPUA
    '81': {'Provinsi': 'Maluku', 'Kota': {'71': 'KOTA AMBON', '01': 'KAB. MALUKU TENGAH'}},
    '82': {'Provinsi': 'Maluku Utara', 'Kota': {'71': 'KOTA TERNATE', '72': 'KOTA TIDORE KEPULAUAN'}},
    '91': {'Provinsi': 'Papua', 'Kota': {'71': 'KOTA JAYAPURA', '03': 'KAB. JAYAPURA'}},
    '92': {'Provinsi': 'Papua Barat', 'Kota': {'71': 'KOTA SORONG', '02': 'KAB. MANOKWARI'}},
}

# Daftar Pekerjaan
LIST_PEKERJAAN = [
    "Belum/Tidak Bekerja", "Pelajar/Mahasiswa", "Pensiunan", "PNS", "TNI", "POLRI",
    "Karyawan Swasta", "Wiraswasta", "Petani/Pekebun", "Nelayan", "Buruh Harian Lepas",
    "Guru", "Dosen", "Dokter", "Bidan", "Perawat", "Sopir", "Pedagang", "Ibu Rumah Tangga"
]

def generate_nik_lengkap(jenis_kelamin, tgl_lahir, kode_prov, kode_kota):
    # 1. Kode Kecamatan (01-10 Random)
    kode_kecamatan = f"{random.randint(1, 10):02d}"
    
    # 2. Tanggal Lahir
    dd = int(tgl_lahir.strftime('%d'))
    mm = tgl_lahir.strftime('%m')
    yy = tgl_lahir.strftime('%y')
    
    # Logika Wanita (Tanggal + 40)
    if jenis_kelamin == 'Perempuan':
        dd += 40
    
    tgl_kode = f"{dd:02d}{mm}{yy}"
    
    # 3. Nomor Urut
    no_urut = f"{random.randint(1, 9999):04d}"
    
    # Gabung NIK
    return f"{kode_prov}{kode_kota}{kode_kecamatan}{tgl_kode}{no_urut}"

def main():
    print(f"=== GENERATOR DATA E-KTP NASIONAL ===")
    print(f"Target: {JUMLAH_DATA} Data")
    # print("Sedang memproses... (Estimasi waktu: 1-3 menit)")
    
    start_time = time.time()
    
    header = ['NIK', 'Nama', 'Provinsi', 'Kota_Kabupaten', 'Tanggal_Lahir', 'Jenis_Kelamin', 'Alamat', 'Agama', 'Status_Perkawinan', 'Pekerjaan']
    
    with open(NAMA_FILE, mode='w', newline='', encoding='utf-8') as file:
        # Buffer size 64kb untuk mempercepat penulisan file
        writer = csv.writer(file)
        writer.writerow(header)
        
        for i in range(JUMLAH_DATA):
            # 1. Pilih Wilayah Random
            prov_code = random.choice(list(DATA_WILAYAH.keys()))
            data_prov = DATA_WILAYAH[prov_code]
            nama_prov = data_prov['Provinsi']
            
            kota_code = random.choice(list(data_prov['Kota'].keys()))
            nama_kota = data_prov['Kota'][kota_code]
            
            # 2. Profil
            gender_raw = random.choice(['L', 'P'])
            jenis_kelamin = 'Laki-Laki' if gender_raw == 'L' else 'Perempuan'
            
            # Faker name kadang lambat, kita pakai random choice sederhana + faker sesekali
            # untuk jutaan data, full faker bisa memakan waktu 10+ menit.
            # Kita tetap pakai faker tapi yang simple.
            if gender_raw == 'L':
                nama = fake.first_name_male() + " " + fake.last_name()
            else:
                nama = fake.first_name_female() + " " + fake.last_name()
            
            # 3. Tanggal Lahir (17-60 tahun)
            usia = random.randint(17, 60)
            tgl_lahir = datetime.now() - timedelta(days=usia*365 + random.randint(0, 360))
            tgl_lahir_str = tgl_lahir.strftime('%d-%m-%Y')
            
            # 4. Generate NIK
            nik = generate_nik_lengkap(jenis_kelamin, tgl_lahir, prov_code, kota_code)
            
            # 5. Lainnya
            alamat = f"Jl. {fake.street_name()} No. {random.randint(1, 200)}"
            agama = random.choice(['Islam', 'Kristen', 'Katolik', 'Hindu', 'Buddha'])
            status = random.choice(['Belum Kawin', 'Kawin', 'Cerai'])
            pekerjaan = random.choice(LIST_PEKERJAAN)
            
            writer.writerow([nik, nama, nama_prov, nama_kota, tgl_lahir_str, jenis_kelamin, alamat, agama, status, pekerjaan])

    end_time = time.time()
    durasi = end_time - start_time
    
    print(f"\nSELESAI! File tersimpan: {NAMA_FILE}")
    print(f"Total Waktu: {durasi:.2f} detik")
    print(f"Rata-rata kecepatan: {JUMLAH_DATA/durasi:.0f} data/detik")

if __name__ == "__main__":
    main()