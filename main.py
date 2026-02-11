import requests
import csv
from datetime import datetime
import pytz
import time
import logging
import os
import subprocess
import sys
from urllib3.util.retry import Retry
from typing import Optional, Dict, Any
from requests.adapters import HTTPAdapter

# ==========================================
# 1. KONFIGURASI (Ganti di sini)
# ==========================================
CONFIG = {
    "SHOP_ID": 287203523,
    "OUTPUT_FILE": 'ratings_shopee.csv',
    "BATCH_SIZE": 50,
    "RATE_LIMIT": 2.0,
    "TARGET_RECORDS": 500  # Total ulasan bertuliskan yang ingin dikumpulkan
}

# Setup Logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# ==========================================
# 2. MESIN SCRAPER
# ==========================================
class ShopeeScraper:
    def __init__(self):
        self.shop_id = CONFIG["SHOP_ID"]
        self.output_file = CONFIG["OUTPUT_FILE"]
        self.batch_size = CONFIG["BATCH_SIZE"]
        self.rate_limit = CONFIG["RATE_LIMIT"]
        self.session = self._setup_session()
        self.base_url = 'https://shopee.co.id/api/v2/shop/get_ratings'
        self.headers = {
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'referer': f'https://shopee.co.id/shop/{self.shop_id}/rating'
        }
        
    def _setup_session(self) -> requests.Session:
        session = requests.Session()
        retry_strategy = Retry(
            total=5,
            backoff_factor=1,
            status_forcelist=[429, 500, 502, 503, 504]
        )
        adapter = HTTPAdapter(max_retries=retry_strategy)
        session.mount("https://", adapter)
        session.mount("http://", adapter)
        return session

    def _get_current_offset(self) -> int:
        """Menghitung total ulasan yang sudah diperiksa berdasarkan file log (jika ada)
        atau memperkirakan dari jumlah baris di CSV."""
        if not os.path.exists(self.output_file):
            return 0
        try:
            with open(self.output_file, 'r', encoding='utf-8') as f:
                # Ini hanya estimasi sederhana, idealnya menggunakan tracking file terpisah
                return sum(1 for line in f) - 1
        except:
            return 0

    def _initialize_csv(self):
        if not os.path.exists(self.output_file):
            with open(self.output_file, 'w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerow(['Username', 'Rating', 'Tanggal', 'Product Name', 'Komentar'])

    def _get_data(self, offset: int) -> Optional[Dict[str, Any]]:
        params = {
            'limit': self.batch_size,
            'offset': offset,
            'shopid': self.shop_id,
            'type': 0
        }
        try:
            response = self.session.get(self.base_url, headers=self.headers, params=params, timeout=15)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"Error fetching data: {str(e)}")
            return None

    def _process_items(self, items: list) -> int:
        indonesia_tz = pytz.timezone('Asia/Jakarta')
        processed_data = []
        
        for item in items:
            komentar_raw = item.get('comment', '')
            if not komentar_raw or komentar_raw.strip() == "":
                continue

            try:
                username = item.get('author_username', 'Anonymous')
                rating = item.get('rating_star', 0)
                timestamp = item.get('submit_time', 0)
                komentar_clean = komentar_raw.replace('\n', ' ').replace('\r', ' ')
                
                product_items = item.get('product_items', [])
                product_name = product_items[0].get('name', 'N/A') if product_items else 'N/A'

                dt = datetime.fromtimestamp(timestamp, tz=pytz.UTC)
                formatted_time = dt.astimezone(indonesia_tz).strftime('%Y-%m-%d %H:%M:%S')

                processed_data.append([username, rating, formatted_time, product_name, komentar_clean])
            except:
                continue
                
        if processed_data:
            with open(self.output_file, 'a', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerows(processed_data)
        
        return len(processed_data)

    def run_one_batch(self, current_offset: int):
        """Menjalankan satu kali pengambilan data"""
        self._initialize_csv()
        response_json = self._get_data(current_offset)
        
        if not response_json or 'data' not in response_json:
            return 0, 0

        items = response_json['data'].get('items', [])
        if not items:
            return 0, 0

        saved_count = self._process_items(items)
        return len(items), saved_count

# ==========================================
# 3. PENJADWAL (SCHEDULER LOGIC)
# ==========================================
def start_automation():
    scraper = ShopeeScraper()
    offset = 0 # Mulai dari awal atau bisa disesuaikan
    
    while True:
        # Cek berapa banyak data yang sudah terkumpul di file
        if os.path.exists(CONFIG["OUTPUT_FILE"]):
            with open(CONFIG["OUTPUT_FILE"], 'r', encoding='utf-8') as f:
                current_records = sum(1 for line in f) - 1
        else:
            current_records = 0

        logger.info(f"Progress: {current_records} / {CONFIG['TARGET_RECORDS']}")

        if current_records >= CONFIG["TARGET_RECORDS"]:
            logger.info("Target tercapai! Menghentikan program.")
            break
        
        logger.info(f"Mengambil data dari API (Offset: {offset})...")
        items_examined, items_saved = scraper.run_one_batch(offset)
        
        if items_examined == 0:
            logger.info("Tidak ada data lagi dari Shopee.")
            break

        offset += items_examined
        logger.info(f"Berhasil menyimpan {items_saved} ulasan baru.")
        
        # Jeda agar tidak kena banned
        time.sleep(CONFIG["RATE_LIMIT"])

if __name__ == "__main__":
    try:
        start_automation()
    except KeyboardInterrupt:
        logger.info("Program dihentikan oleh pengguna.")