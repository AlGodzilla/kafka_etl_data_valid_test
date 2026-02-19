## Desain skema bintang untuk data warehouse retail

Bagian ini ceritain skema bintang (star schema) yang simpel buat toko retail.  Intinya kita simpan info pelanggan, detail produk, transaksi penjualan per baris, dan laporan penjualan harian yang di‑aggregate.  Tujuannya supaya query kaya **total sales per kategori produk per hari** atau **total sales per wilayah per bulan** bisa jalan cepet.

### Tabel faktanya

Pusat dari skema bintang adalah **tabel fakta**.  Di sini namanya **FactSales** yang nyimpan setiap transaksi dan refer ke tabel dimensi di sekelilingnya:

* **FactSales**
  * `sale_id` – kunci utama (surrogate key)
  * `date_id` – FK ke dimensi tanggal
  * `customer_id` – FK ke dimensi customer
  * `product_id` – FK ke dimensi produk
  * `store_id` – FK ke dimensi store atau region
  * `quantity` – jumlah unit yang terjual
  * `total_amount` – jumlah uang dari penjualan (biasanya price × quantity)

Tabel ini cuma berisi kunci dan angka yang dihitung.  Setiap baris mewakili satu transaksi.

### Tabel dimensi

Tabel dimensi ngasih atribut deskriptif buat grouping dan filtering.  Tabel‑tabel ini di‑denormalisasi biar join ke fact cepat tanpa banyak lookup.

* **dim_customer** – info demografi dan lokasi pelanggan
  * `customer_id` (PK)
  * `first_name`, `last_name`, `age`, `gender`
  * `city`, `state`, `country`

* **dim_product** – atribut produk
  * `product_id` (PK)
  * `product_name`, `category`, `brand`
  * `unit_price`

* **dim_date** – atribut tanggal/kalender
  * `date_id` (PK) – biasanya format YYYYMMDD
  * `date`, `day`, `month`, `year`, `weekday`
  * `month_name`, `quarter`

* **dim_store** – info toko atau titik penjualan (bisa juga region)
  * `store_id` (PK)
  * `store_name`
  * `city`, `state`, `country`

### Tabel fakta agregat (opsional)

Buat laporan harian per produk atau per wilayah bisa disiapin tabel fakta lain yang udah di‑aggregate terlebih dahulu.  Misal **FactDailySales**:

* `date_id` – FK ke dim_date
* `product_id` – FK ke dim_product
* `store_id` – FK ke dim_store
* `total_quantity`
* `total_amount`

Tabel ini diisi dari ringkasan FactSales dan mempercepat query agregat harian atau bulanan.

### Kenapa skema ini?

* **Jelas dan cepat:** Setiap dimensi punya tujuan spesifik dan di‑denormalisasi, jadi join lebih sederhana dan query jalan lebih cepat.
* **Fleksibel:** Tabel fakta nyimpan transaksi detail; tabel agregat kasih shortcut buat laporan umum.
* **Gampang dirawat:** Pakai surrogate key supaya data di dimensi bisa berubah tanpa rusak referensi.  Kalau butuh versi (slowly changing dimension) bisa tambahin kolom versi.

Lihat diagram di `schema_diagram.png` buat gambaran visualnya.
