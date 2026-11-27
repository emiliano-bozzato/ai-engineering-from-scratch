"""
Exercise 03 - CSV vs Parquet

Obiettivo:
- Caricare un dataset Hugging Face
- Esportare gli stessi dati in CSV e Parquet
- Confrontare le dimensioni dei file
- Verificare l'integrità dei dati esportati
"""

from pathlib import Path
from tempfile import TemporaryDirectory

from datasets import load_dataset

DATASET_NAME = "cornell-movie-review-data/rotten_tomatoes"
DATASET_SPLIT = "train"


def main():
    print("=" * 60)
    print("Exercise 03 - CSV vs Parquet")
    print("=" * 60)

    # 1. Caricamento del dataset
    print("\n--- Loading dataset ---")

    dataset = load_dataset(
        DATASET_NAME,
        split=DATASET_SPLIT,
    )

    print(f"Dataset: {DATASET_NAME}")
    print(f"Split: {DATASET_SPLIT}")
    print(f"Rows: {len(dataset):,}")
    print(f"Columns: {dataset.column_names}")

    # 2. Creazione di una directory temporanea
    with TemporaryDirectory(prefix="csv_parquet_") as temp_dir:
        output_dir = Path(temp_dir)

        csv_path = output_dir / "rotten_tomatoes.csv"
        parquet_path = output_dir / "rotten_tomatoes.parquet"

        # 3. Esportazione CSV
        print("\n--- Exporting CSV ---")

        dataset.to_csv(str(csv_path))

        # 4. Esportazione Parquet
        print("\n--- Exporting Parquet ---")

        dataset.to_parquet(str(parquet_path))

        # 5. Dimensioni dei file
        csv_size = csv_path.stat().st_size
        parquet_size = parquet_path.stat().st_size

        # 6. Calcolo delle metriche
        reduction = (1 - parquet_size / csv_size) * 100
        compression_ratio = csv_size / parquet_size

        print("\n--- File size comparison ---")

        print(f"CSV size:       {csv_size:,} bytes")
        print(f"Parquet size:   {parquet_size:,} bytes")
        print(f"Space saving:   {reduction:.2f}%")
        print(f"Size ratio:     {compression_ratio:.2f}x")

        # 7. Verifica dei dati esportati
        print("\n--- Data integrity verification ---")

        csv_dataset = load_dataset(
            "csv",
            data_files=str(csv_path),
            split="train",
        )

        parquet_dataset = load_dataset(
            "parquet",
            data_files=str(parquet_path),
            split="train",
        )

        original_rows = len(dataset)
        csv_rows = len(csv_dataset)
        parquet_rows = len(parquet_dataset)

        print(f"Original rows:  {original_rows:,}")
        print(f"CSV rows:       {csv_rows:,}")
        print(f"Parquet rows:   {parquet_rows:,}")

        assert (
            original_rows == csv_rows == parquet_rows
        ), "Row count mismatch between formats"

        assert dataset.column_names == csv_dataset.column_names, "CSV column mismatch"

        assert (
            dataset.column_names == parquet_dataset.column_names
        ), "Parquet column mismatch"

        print("\nData integrity checks passed.")

    print("\nTemporary files automatically removed.")

    print("\n" + "=" * 60)
    print("Exercise completed successfully")
    print("=" * 60)


if __name__ == "__main__":
    main()
