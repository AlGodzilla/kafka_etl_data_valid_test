"""
Versi optimasi dari ETL sederhana yang memfilter baris berdasarkan harga
dan mengagregasi total per kategori.  Script ini membaca CSV secara bertahap
(chunk) agar tidak memakan banyak memori, dan mengatur tipe data kolom secara eksplisit.

Cara pakai:

    python optimized_script.py --input large_file.csv --output output.csv

Jika tidak diberikan argumen, script menggunakan `large_file.csv` dan `output.csv`.
"""

import argparse
from collections import defaultdict
import pandas as pd


def process_file(input_path: str, output_path: str, chunksize: int = 100_000) -> None:
    """Baca CSV secara bertahap dan tulis total per kategori ke file output."""
    # Total sementara per kategori
    totals = defaultdict(float)

    # Definisi tipe kolom untuk menghemat memori
    dtypes = {
        'price': 'float32',
        'category': 'category',
    }
    usecols = ['price', 'category']

    for chunk in pd.read_csv(input_path, chunksize=chunksize, usecols=usecols, dtype=dtypes):
        # Filter baris dengan price > 100
        filtered = chunk[chunk['price'] > 100]
        if filtered.empty:
            continue
        # Group by kategori dan jumlahkan kolom price
        grouped = filtered.groupby('category', sort=False)['price'].sum()
        for cat, value in grouped.items():
            totals[str(cat)] += float(value)

    # Convert dict totals ke DataFrame dan tulis ke CSV
    result_df = pd.DataFrame(
        [(category, total) for category, total in totals.items()],
        columns=['category', 'price_sum'],
    )
    result_df.to_csv(output_path, index=False)
    print(f"Menulis {len(result_df)} baris hasil agregat ke {output_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Filter dan aggregate CSV besar per kategori.")
    parser.add_argument('--input', default='large_file.csv', help='Path to the input CSV file')
    parser.add_argument('--output', default='output.csv', help='Path to the aggregated CSV output')
    parser.add_argument('--chunksize', type=int, default=100_000, help='Number of rows per chunk')
    args = parser.parse_args()
    process_file(args.input, args.output, args.chunksize)


if __name__ == '__main__':
    main()