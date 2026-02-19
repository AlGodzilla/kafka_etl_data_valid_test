## Analisis job ETL yang lambat

Script yang diberikan seperti berikut:

```python
import pandas as pd

data = pd.read_csv('large_file.csv')
filtered_data = data[data['price'] > 100]
result = filtered_data.groupby('category').sum()
result.to_csv('output.csv')
```

Script ini membaca CSV berukuran sangat besar (bisa mencapai 10 juta baris), memfilter baris dengan harga > 100, lalu melakukan grup berdasarkan kategori.  Untuk dataset kecil hal ini masih layak, tetapi ketika datanya besar kodenya menjadi lambat dan boros memori.  Berikut beberapa masalahnya:

* **Semua file dibaca masuk memori.**  `pd.read_csv` langsung memuat semua data ke DataFrame.  Bila file berisi 10 juta baris dan beberapa kolom, RAM bisa penuh dan membuat komputer sangat lambat.
* **Tipe data tidak diatur.**  Pandas menebak tipe data dari contoh.  Jadinya kolom `price` menggunakan float64, padahal float32 cukup.  Kolom kategori disimpan sebagai `object`, yang boros memori.
* **Diproses single‑thread.**  Semua operasi berjalan di satu proses.  Filtering dan groupby jutaan baris butuh waktu lama.

### Teknik optimasi

1. **Baca file per potongan (chunk).**  Gunakan parameter `chunksize` di `read_csv` agar kita membaca data sedikit demi sedikit.  Setiap chunk disaring dan diagregasi terlebih dahulu, kemudian hasilnya digabungkan.  Cara ini mencegah RAM cepat habis.
2. **Tentukan tipe kolom secara eksplisit.**  Definisikan `dtype` untuk setiap kolom.  Misalnya `price` dapat menggunakan float32 dan `category` dijadikan tipe kategorikal.  Tipe kategorikal menyimpan nilai unik saja; sisanya menjadi pemetaan integer sehingga lebih hemat.
3. **Agregasi incremental.**  Jangan menggabungkan DataFrame per chunk.  Simpan hasil penjumlahan per kategori di dictionary dan perbarui setiap chunk.  Cara ini lebih ringan daripada menggabungkan DataFrame.
4. **Lewati kolom yang tidak perlu.**  Jika file memiliki kolom lain, lewati dengan `usecols` saat membaca.  Membaca data lebih sedikit berarti IO lebih cepat.
5. **Paralel bila perlu.**  Jika datanya semakin besar atau waktu terbatas, Anda dapat menggunakan Dask atau Spark untuk pemrosesan paralel.  Namun untuk kebanyakan kasus, pendekatan chunk sederhana ini sudah cukup pada satu mesin.

Lihat `optimized_script.py` di folder ini.  Script tersebut merupakan implementasi tips di atas dan dapat menangani puluhan juta baris tanpa membuat RAM habis.
