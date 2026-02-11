# 🛒 Shopee Reviews Scraper Ultimate

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python)
![Shopee](https://img.shields.io/badge/Target-Shopee-orange?style=for-the-badge&logo=shopee)
![Status](https://img.shields.io/badge/Status-Active-success?style=for-the-badge)

**Shopee Reviews Scraper Ultimate** adalah tool otomatis berbasis Python untuk mengambil data ulasan pembeli dari toko Shopee menggunakan **Internal API** (tanpa Selenium / browser automation).

Script ini dirancang agar:

- ⚡ Cepat  
- 🧠 Cerdas  
- 🔁 Bisa melanjutkan proses otomatis  
- 🛡️ Lebih aman dari block  

---

## ✨ Fitur Utama

### ✅ Tanpa Browser (Headless)
Menggunakan HTTP request langsung ke API internal Shopee, sehingga:
- Tidak perlu Chrome / Firefox
- Lebih ringan
- Lebih cepat
- Lebih stabil

---

### ✅ Smart Filtering
- Otomatis melewati rating yang hanya berisi bintang tanpa komentar
- Hanya menyimpan ulasan yang memiliki teks

---

### ✅ Data Cleaning
- Menghapus karakter newline (`\n`)
- Membersihkan komentar agar format CSV tetap rapi
- Mencegah error parsing

---

### ✅ Auto Resume System
Script akan:
1. Mengecek file CSV
2. Menghitung jumlah data yang sudah ada
3. Melanjutkan dari offset terakhir  

Tidak akan mulai dari nol jika file sudah berisi data.

---

### ✅ Anti-Block Mechanism
- Rate limiting (delay antar request)
- Rotasi User-Agent
- Request bertahap sesuai batas aman

---

### ✅ Konversi Timestamp
Timestamp server otomatis dikonversi ke format:

```
YYYY-MM-DD HH:MM:SS
```

---

# 📂 Struktur Data Output

Data disimpan dalam file `.csv` dengan struktur berikut:

| Username        | Rating (⭐) | Tanggal               | Nama Produk             | Komentar |
|-----------------|------------|-----------------------|--------------------------|----------|
| budi_santoso    | 5          | 2023-10-25 14:30:00   | Casio G-Shock GA-2100    | Barang original, pengiriman cepat mantap! |
| siti_aminah     | 4          | 2023-10-24 09:15:00   | Casio Vintage A168       | Bagus sih tapi box agak penyok dikit. |

---

# 🚀 Cara Penggunaan

## 1️⃣ Persiapan Lingkungan

Pastikan Python sudah terinstall.

Cek versi:

```bash
python --version
```

Minimal Python 3.8+

---

## 2️⃣ Install Dependencies

Buat file `requirements.txt`:

```
requests>=2.31.0
pytz>=2023.3
urllib3>=2.0.0
```

Install dengan:

```bash
pip install -r requirements.txt
```

---

## 3️⃣ Konfigurasi Script

Buka file:

```
shopee_scraper.py
```

Edit bagian konfigurasi:

```python
CONFIG = {
    "SHOP_ID": 287203523,
    "OUTPUT_FILE": "data_ulasan.csv",
    "BATCH_SIZE": 50,
    "RATE_LIMIT": 2.0,
    "TARGET_RECORDS": 1000
}
```

### 📌 Penjelasan Konfigurasi

| Parameter | Fungsi |
|------------|--------|
| SHOP_ID | ID toko target |
| OUTPUT_FILE | Nama file output CSV |
| BATCH_SIZE | Jumlah data per request (maksimal 50) |
| RATE_LIMIT | Delay antar request (detik) |
| TARGET_RECORDS | Jumlah total ulasan yang ingin diambil |

---

### 💡 Cara Mendapatkan SHOP_ID

1. Buka halaman toko Shopee via desktop
2. Lihat URL

Contoh:

```
https://shopee.co.id/shop/287203523/search
```

Maka `SHOP_ID` adalah:

```
287203523
```

---

## 4️⃣ Jalankan Script

```bash
python shopee_scraper.py
```

Terminal akan menampilkan progress secara real-time.

---

# ⚙️ Cara Kerja Script

Proses scraping berjalan dalam loop:

1. 📄 Mengecek file CSV
2. 🔍 Mengirim request ke endpoint `get_ratings`
3. 🧹 Memfilter rating kosong
4. 🧩 Parsing data penting:
   - Username
   - Rating
   - Timestamp
   - Nama Produk
   - Komentar
5. 💾 Menyimpan ke CSV (append mode)
6. ⏳ Delay sesuai RATE_LIMIT
7. 🔁 Ulangi sampai target tercapai

---

# 🛡️ Disclaimer

Program ini dibuat untuk:

- Edukasi
- Analisis data pribadi
- Research

Gunakan secara bijak dan etis.

Jangan melakukan spam request berlebihan yang dapat:
- Membebani server
- Menyebabkan IP diblokir
- Mengakibatkan pembatasan akses akun

Penulis tidak bertanggung jawab atas penyalahgunaan script.

---

# ❤️ Dibuat dengan Python

<p align="center">
  Dibuat dengan ❤️ menggunakan Python
</p>
