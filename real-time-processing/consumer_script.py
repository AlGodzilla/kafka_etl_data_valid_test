"""
Consumer Kafka yang mendengarkan topik `clickstream` untuk menghitung berapa kali
event **view** terjadi per produk.  Hasil hitungannya disimpan di
database SQLite (`clickstream.db`) pada tabel `product_views`.

Pesan harus berupa JSON yang memiliki kunci `event` dan `product_id`.
Hanya pesan dengan `event` = `view` yang dihitung.
"""

import json
from kafka import KafkaConsumer
import sqlite3


def ensure_table(conn: sqlite3.Connection) -> None:
    """Buat tabel `product_views` jika belum ada."""
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS product_views (
            product_id TEXT PRIMARY KEY,
            view_count INTEGER
        )
        """
    )
    conn.commit()


def update_view_count(conn: sqlite3.Connection, product_id: str) -> None:
    """Menambah counter view untuk satu produk, melakukan insert jika belum ada."""
    cur = conn.cursor()
    cur.execute("SELECT view_count FROM product_views WHERE product_id = ?", (product_id,))
    row = cur.fetchone()
    if row:
        new_count = row[0] + 1
        cur.execute(
            "UPDATE product_views SET view_count = ? WHERE product_id = ?",
            (new_count, product_id),
        )
    else:
        new_count = 1
        cur.execute(
            "INSERT INTO product_views (product_id, view_count) VALUES (?, ?)",
            (product_id, new_count),
        )
    conn.commit()
    return new_count


def main() -> None:
    # Koneksi ke SQLite.  File database akan dibuat jika belum ada.
    db_path = 'clickstream.db'
    conn = sqlite3.connect(db_path)
    ensure_table(conn)

    # Siapkan Kafka consumer.  Ganti `localhost:9092` jika broker Anda berbeda.
    consumer = KafkaConsumer(
        'clickstream',
        bootstrap_servers=['localhost:9092'],
        value_deserializer=lambda m: json.loads(m.decode('utf-8')),
        auto_offset_reset='earliest',
        enable_auto_commit=True,
        group_id='clickstream_consumers',
    )

    print("Mendengarkan pesan di topik 'clickstream' ...")
    for message in consumer:
        event = message.value
        if event.get('event') == 'view':
            product_id = str(event.get('product_id'))
            count = update_view_count(conn, product_id)
            print(f"product_id={product_id} view_count={count}")


if __name__ == '__main__':
    main()