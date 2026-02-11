# 🛒 Shopee Reviews Scraper Ultimate (All-in-One)

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python)
![Shopee](https://img.shields.io/badge/Target-Shopee-orange?style=for-the-badge&logo=shopee)
![Status](https://img.shields.io/badge/Status-Active-success?style=for-the-badge)

Tool Python otomatis untuk mengumpulkan ulasan pembeli dari Shopee menggunakan **Internal API**. Script ini dirancang dalam satu file (`main.py`) untuk kemudahan penggunaan tanpa ribet.

---

## ✨ Fitur Utama

✅ **Smart Filtering:** Otomatis melewati (skip) ulasan yang hanya berisi rating tanpa teks komentar.  
✅ **Auto-Resume:** Cerdas mendeteksi jumlah baris di CSV dan melanjutkan scraping tanpa duplikasi data.  
✅ **Clean Data:** Menghapus karakter baris baru (*newline*) agar file CSV tetap rapi dan mudah diolah.  
✅ **Retry Mechanism:** Mencoba ulang otomatis jika koneksi terputus atau terkena limit server.

---

## 🚀 Cara Penggunaan

### 1️⃣ Persiapan Environment

Pastikan Python sudah terinstall di komputer kamu.

Install library yang diperlukan:

```bash
pip install -r requirements.txt
```

Isi file `requirements.txt`:

```
requests>=2.32.3
pytz>=2025.1
urllib3>=2.6.3
pandas>=2.2.3
openpyxl>=3.1.0
```

---

### 2️⃣ Cara Mendapatkan Shop ID (ID Toko)

1. Buka salah satu produk dari toko target di Shopee.
2. Perhatikan alamat URL di bagian atas browser.

Format URL:

```
shopee.co.id/Nama-Produk-i.[SHOP_ID].[ITEM_ID]
```

Contoh:

```
https://shopee.co.id/Sarung-Batik-Eksklusif-i.376429801.8011333939
```

Maka:

```
Shop ID  : 376429801
Item ID  : 8011333939 (abaikan bagian ini)
```

---

### 3️⃣ Konfigurasi Program

Buka file `main.py` dan edit bagian `CONFIG`:

```python
CONFIG = {
    "SHOP_ID": 376429801,
    "OUTPUT_FILE": "ratings_shopee.csv",
    "BATCH_SIZE": 50,
    "RATE_LIMIT": 2.0,
    "TARGET_RECORDS": 500
}
```

#### 📌 Penjelasan Konfigurasi

| Parameter | Fungsi |
|------------|--------|
| SHOP_ID | ID toko target |
| OUTPUT_FILE | Nama file hasil scraping |
| BATCH_SIZE | Jumlah data per request (maks 50) |
| RATE_LIMIT | Delay antar request (detik) |
| TARGET_RECORDS | Jumlah ulasan yang ingin diambil |

---

### 4️⃣ Jalankan Scraper

```bash
python main.py
```

Script akan berjalan otomatis hingga target ulasan tercapai.

---

## ⚙️ Cara Kerja Script

1. **Inisialisasi**  
   Mengecek apakah file `ratings_shopee.csv` sudah ada untuk menentukan progress terakhir.

2. **Fetching**  
   Mengambil data ulasan secara bertahap melalui API Shopee.

3. **Validation**  
   Memeriksa apakah ulasan memiliki teks komentar. Jika kosong, ulasan akan di-skip.

4. **Saving**  
   Menyimpan ulasan valid ke file CSV.

5. **Looping**  
   Proses berulang sampai jumlah ulasan sesuai `TARGET_RECORDS` tercapai.

---

## 📝 NOTE

Jika jumlah data yang didapat sudah **melebihi atau dirasa cukup dari TARGET_RECORDS**, kamu boleh menghentikan program secara manual dengan menekan:

```
CTRL + C
```

Menghentikan dengan `CTRL + C` aman dilakukan karena data sudah tersimpan secara bertahap (append) ke file CSV.

---

## 📂 Struktur Output CSV

| Username | Rating | Tanggal | Produk | Komentar |
|----------|--------|----------|---------|-----------|
| user123  | 5 | 2025-02-01 13:45:22 | Sarung Batik Eksklusif | Barang bagus dan pengiriman cepat |
| user456  | 4 | 2025-02-02 09:12:10 | Sarung Batik Eksklusif | Kualitas oke tapi packaging kurang |

---

## ⚠️ Disclaimer

Script ini dibuat untuk tujuan:

- Pembelajaran
- Eksperimen API
- Riset data pribadi

Gunakan secara bijak dan hindari melakukan request berlebihan dalam waktu singkat agar tidak membebani server pihak ketiga.

Penulis tidak bertanggung jawab atas penyalahgunaan script atau pemblokiran IP/akun.

---

## ❤️ Dibuat dengan Python

<p align="center">
  Dibuat dengan ❤️ menggunakan Python
</p>
