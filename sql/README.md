# Penjelasan solusi SQL

Direktori ini berisi skrip SQL untuk menyelesaikan tiga tugas dasar yang berkaitan dengan data penjualan.  Setiap berkas `.sql` memuat satu query.  Berikut ringkasan pendekatan yang saya ambil:

1. **`task1_total_spending.sql`** – Menghitung total pengeluaran per pengguna.  Query ini menjumlahkan kolom `amount` di tabel `orders` dan mengelompokkan hasilnya berdasarkan `user_id`.  Hasilnya menunjukkan setiap `user_id` beserta total belanja yang sudah dilakukan.

2. **`task2_city_highest_orders.sql`** – Menemukan kota dengan jumlah nilai order terbesar.  Skrip ini melakukan `JOIN` antara tabel `users` dan `orders` pada kolom `user_id`, kemudian menjumlahkan `amount` per kolom `city`.  Hasilnya diurutkan menurun berdasarkan total, dan diambil baris pertama (`LIMIT 1`) untuk mendapatkan kota dengan nilai order tertinggi.

3. **`task3_query_optimization.sql`** – Contoh optimasi query.  Di bagian awal berkas terdapat query yang kurang efisien sebagai komentar; setelah itu ada versi yang dioptimalkan.  Langkah optimasi yang dilakukan meliputi:
   - Mengurangi jumlah kolom di bagian `GROUP BY` sehingga operasi agregasi lebih ringan.
   - Menggunakan `INNER JOIN` alih‑alih `LEFT JOIN` apabila yang dibutuhkan hanya pengguna yang memiliki order.
   - Menambahkan indeks pada `orders.user_id` untuk mempercepat penggabungan dan agregasi.

Dengan pemisahan per berkas ini, Anda bisa menjalankan setiap query secara terpisah di database pilihan Anda untuk memverifikasi hasil.