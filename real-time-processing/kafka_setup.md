## Menjalankan real‑time pipeline di Windows 11

Dokumen ini menjelaskan cara menyiapkan lingkungan Kafka lokal, menjalankan
script consumer yang telah disediakan, serta cara mengetesnya di Windows 11.
Instruksi menggunakan Docker Compose untuk mempermudah instalasi Kafka dan
ZooKeeper serta Python virtual environment untuk instalasi dependensi.

### 1. Siapkan `docker-compose.yml`

Buat berkas `docker-compose.yml` di folder `real‑time‑processing` dengan isi
sebagai berikut.  Berkas ini sudah disertakan di repository ini, tetapi
instruksi di sini menjelaskan komponennya:

```yaml
services:
  zookeeper:
    image: confluentinc/cp-zookeeper:7.4.0
    container_name: zookeeper
    environment:
      ZOOKEEPER_CLIENT_PORT: 2181
      ZOOKEEPER_TICK_TIME: 2000

  kafka:
    image: confluentinc/cp-kafka:7.4.0
    container_name: kafka
    depends_on:
      - zookeeper
    ports:
      - "9092:9092"
    environment:
      KAFKA_BROKER_ID: 1
      KAFKA_ZOOKEEPER_CONNECT: 'zookeeper:2181'
      KAFKA_LISTENER_SECURITY_PROTOCOL_MAP: PLAINTEXT:PLAINTEXT
      KAFKA_ADVERTISED_LISTENERS: PLAINTEXT://localhost:9092
      KAFKA_OFFSETS_TOPIC_REPLICATION_FACTOR: 1
      KAFKA_TRANSACTION_STATE_LOG_MIN_ISR: 1
      KAFKA_TRANSACTION_STATE_LOG_REPLICATION_FACTOR: 1
```

Berkas ini mendefinisikan dua service: `zookeeper` dan `kafka` dengan
image dari Confluent versi 7.4.0.  Kafka di‑expose pada port 9092 dan
mengiklankan dirinya sebagai `localhost:9092` sehingga script konsumer dan
produser di Windows dapat terhubung dengan mudah.

### 2. Install dependensi Python

Pada folder yang sama terdapat `requirements.txt` yang hanya berisi paket
`kafka-python==2.0.2`.  Buat environment terisolasi dan instal paket:

```bash
python -m venv venv
venv\Scripts\activate   # gunakan `source venv/bin/activate` di Git Bash
pip install -r requirements.txt
```

### 3. Jalankan Kafka

Gunakan Docker Compose untuk menyalakan Zookeeper dan Kafka:

```bash
docker-compose up -d
```

Pastikan kedua kontainer berjalan dengan `docker ps`.  Setelah itu,
buat topik `clickstream` sekali saja:

```bash
docker exec -it kafka kafka-topics --create --topic clickstream --bootstrap-server localhost:9092 --partitions 1 --replication-factor 1
```

### 4. Jalankan consumer

Script `consumer_script.py` membaca pesan dari topik `clickstream`,
menyaring event `view` dan menyimpan hitungan ke SQLite `clickstream.db`.
Jalankan script ini di terminal terpisah:

```bash
python consumer_script.py
```

Output yang diharapkan akan menampilkan `product_id` dan `view_count`
setiap kali consumer menerima pesan view baru.

### 5. Jalankan produser untuk pengujian

Untuk menghasilkan data uji, jalankan script `producer.py`.  Script ini
secara berkala mengirim pesan acak ke topik `clickstream` setiap detik:

```bash
python producer.py
```

Anda akan melihat pesan acak dicetak di terminal produser.  Di
terminal consumer Anda akan melihat hitungan view per produk bertambah
kapan pun event `view` dikirim.

### 6. Periksa hasil menggunakan query

Setelah beberapa pesan diproses, Anda bisa memverifikasi isi database
menggunakan script `query_results.py`:

```bash
python query_results.py
```

Script tersebut akan membuka `clickstream.db`, membaca tabel `product_views`
dan mencetak hasil agregasi yang disusun oleh consumer.  Apabila belum
terdapat data, pesan bahwa data belum ada akan ditampilkan.

### 7. Alternatif manual

Selain menggunakan produser, Anda bisa mengirim pesan ke Kafka secara
manual menggunakan CLI di dalam kontainer Kafka:

```bash
docker exec -it kafka kafka-console-producer --broker-list localhost:9092 --topic clickstream
```

Kemudian ketik pesan JSON satu per baris, misalnya:

```json
{"user_id": "101", "timestamp": "2023-12-01T12:00:00", "event": "view", "product_id": "501"}
{"user_id": "102", "timestamp": "2023-12-01T12:01:00", "event": "view", "product_id": "501"}
{"user_id": "103", "timestamp": "2023-12-01T12:02:00", "event": "click", "product_id": "502"}
```

Consumer akan memproses pesan tersebut jika berjalan, dan script query
akan menampilkan hasilnya.

---

Dengan konfigurasi ini, pipeline real‑time Anda akan bekerja mulus
di Windows 11 menggunakan Docker, Python, dan SQLite.  Dokumentasi ini
memberikan langkah lengkap untuk menyalakan, menjalankan, dan menguji
pipeline dari end‑to‑end.