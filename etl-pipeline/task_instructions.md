## ETL pipeline instructions

Di folder ini ada pipeline batch sederhana untuk menangani data pesanan.  Saya membaca file CSV, menghitung total per order, memberi label kategori untuk tiap produk, lalu menyimpan hasilnya ke file CSV baru serta ke database SQLite.  Script‑nya memakai Python dengan bantuan pandas dan SQLAlchemy.

### Langkah‑langkah

1. **Extract:**
   Script `etl_script.py` akan membaca file `raw_data.csv` menggunakan pandas.  Kolom yang wajib ada: `order_id`, `user_id`, `order_date`, `product_id`, `price` serta `quantity`.

2. **Transform:**
   * Membuat kolom baru `total_amount` dari `price * quantity` untuk tiap baris.
   * Membuat kolom `category` dengan mapping dari `product_id` ke kategori teks.  Mapping sederhana sudah ada di script; jika ID tidak dikenal, otomatis menjadi `Other`.

3. **Load:**
   * Data yang sudah dibersihkan disimpan ke database SQLite melalui SQLAlchemy.  Nama tabelnya `orders` dan file DB‑nya `transformed_data.db`.
   * Hasilnya juga ditulis ke file `transformed_data.csv` supaya mudah diperiksa dengan spreadsheet.

### Cara menjalankan

Pipeline berada di `etl_script.py`.  Pastikan Anda memiliki Python 3.  Jika ingin memisahkan environment, buat virtualenv dan instal dependensinya:

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Kemudian jalankan script‑nya:

```bash
python etl_script.py
```

Script akan membaca `raw_data.csv` dan membuat `transformed_data.csv` serta `transformed_data.db` di folder ini.  Anda bisa membuka database itu dengan SQLite CLI atau alat lain.  Tabel yang digunakan bernama `orders`.

### Asumsi dan keterbatasan

* Mapping `product_id` ke `category` sengaja sederhana: 501 dianggap **Electronics**, 502 dianggap **Home**, sisanya menjadi **Other**.  Di dunia nyata mapping ini biasanya berasal dari tabel referensi.
* Semua angka dibaca sebagai float; untuk produksi sebaiknya gunakan tipe data yang tepat (misal `Decimal` atau simpan uang dalam satuan terkecil).
* Contoh ini menggunakan SQLite demi kemudahan.  Jika ingin menyimpan ke database lain (misal PostgreSQL) tinggal ganti connection string di script.
