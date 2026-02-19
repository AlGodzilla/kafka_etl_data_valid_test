"""Script ETL sederhana untuk memproses data order.

Script ini akan membaca `raw_data.csv` di folder ini, menghitung total per order,
memberi kategori pada produk, lalu menyimpan data hasil olahan ke file CSV
dan SQLite.  Jika ingin mengganti nama file atau connection string,
silakan ubah variabel di bawah ini.  Saya menulis komentar dengan campuran
bahasa Indonesia dan Inggris agar tetap santai tapi informatif.
"""

import pandas as pd
from sqlalchemy import create_engine


def main() -> None:
    # Baca file sumber
    input_file = 'raw_data.csv'
    df = pd.read_csv(input_file)

    # Hitung total_amount: price * quantity
    df['total_amount'] = df['price'] * df['quantity']

    # Mapping product_id ke category.  Dapat Anda perluas sendiri jika perlu.
    category_map = {
        501: 'Electronics',
        502: 'Home',
    }
    df['category'] = df['product_id'].map(category_map).fillna('Other')

    # Simpan hasil ke database SQLite
    db_uri = 'sqlite:///transformed_data.db'
    engine = create_engine(db_uri)
    df.to_sql('orders', engine, if_exists='replace', index=False)

    # Juga simpan ke CSV supaya mudah diperiksa
    output_file = 'transformed_data.csv'
    df.to_csv(output_file, index=False)

    print(f"Berhasil memproses {len(df)} baris.  Hasilnya ada di {output_file} dan transformed_data.db")


if __name__ == '__main__':
    main()