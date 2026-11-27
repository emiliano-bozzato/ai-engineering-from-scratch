"""
Exercise 04 - Reproducible Dataset Splitting

Obiettivo:
- Caricare un dataset Hugging Face
- Creare split Train / Validation / Test (70/15/15)
- Utilizzare un seed fisso
- Verificare le dimensioni degli split
- Verificare la riproducibilità
- Verificare l'assenza di sovrapposizioni
"""

from datasets import load_dataset

DATASET_NAME = "cornell-movie-review-data/rotten_tomatoes"
DATASET_SPLIT = "train"

RANDOM_SEED = 42


def create_splits(dataset, seed):
    """
    Create reproducible 70/15/15 dataset splits.
    """

    # First split: 70% train, 30% remaining
    first_split = dataset.train_test_split(
        test_size=0.30,
        seed=seed,
    )

    train_ds = first_split["train"]
    remaining_ds = first_split["test"]

    # Second split: remaining 30% divided equally
    second_split = remaining_ds.train_test_split(
        test_size=0.50,
        seed=seed,
    )

    val_ds = second_split["train"]
    test_ds = second_split["test"]

    return train_ds, val_ds, test_ds


def main():
    print("=" * 60)
    print("Exercise 04 - Dataset Splitting")
    print("=" * 60)

    # 1. Load dataset
    print("\n--- Loading dataset ---")

    dataset = load_dataset(
        DATASET_NAME,
        split=DATASET_SPLIT,
    )

    total_rows = len(dataset)

    print(f"Dataset: {DATASET_NAME}")
    print(f"Original rows: {total_rows:,}")
    print(f"Random seed: {RANDOM_SEED}")

    # 2. Create splits
    print("\n--- Creating splits ---")

    train_ds, val_ds, test_ds = create_splits(
        dataset,
        RANDOM_SEED,
    )

    # 3. Verify sizes
    print("\n--- Split sizes ---")

    splits = {
        "Train": train_ds,
        "Validation": val_ds,
        "Test": test_ds,
    }

    for name, split in splits.items():
        percentage = len(split) / total_rows * 100

        print(f"{name:<12}: " f"{len(split):>5,} rows " f"({percentage:.2f}%)")

    # 4. Verify total rows
    print("\n--- Row count verification ---")

    split_total = sum(len(split) for split in splits.values())

    assert split_total == total_rows, "Total row count mismatch"

    print(f"Original rows: {total_rows:,}")
    print(f"Split total:   {split_total:,}")
    print("Row count verification passed.")

    # 5. Verify reproducibility
    print("\n--- Reproducibility verification ---")

    train_ds_2, val_ds_2, test_ds_2 = create_splits(
        dataset,
        RANDOM_SEED,
    )

    assert train_ds._fingerprint == train_ds_2._fingerprint
    assert val_ds._fingerprint == val_ds_2._fingerprint
    assert test_ds._fingerprint == test_ds_2._fingerprint

    print("All splits have matching fingerprints.")
    print("Reproducibility verification passed.")

    # 6. Verify no overlapping source rows
    print("\n--- Overlap verification ---")

    # Add unique source identifiers before splitting
    indexed_dataset = dataset.add_column(
        "source_id",
        list(range(total_rows)),
    )

    indexed_train, indexed_val, indexed_test = create_splits(
        indexed_dataset,
        RANDOM_SEED,
    )

    train_ids = set(indexed_train["source_id"])
    val_ids = set(indexed_val["source_id"])
    test_ids = set(indexed_test["source_id"])

    assert train_ids.isdisjoint(val_ids)
    assert train_ids.isdisjoint(test_ids)
    assert val_ids.isdisjoint(test_ids)

    assert len(train_ids | val_ids | test_ids) == total_rows

    print("No overlapping source rows detected.")
    print("Overlap verification passed.")

    print("\n" + "=" * 60)
    print("Exercise completed successfully")
    print("=" * 60)


if __name__ == "__main__":
    main()
