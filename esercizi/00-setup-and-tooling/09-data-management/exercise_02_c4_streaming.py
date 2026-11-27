"""
Exercise 02 - C4 Dataset Streaming

Obiettivo:
- Caricare C4 in modalità streaming
- Elaborare esempi per circa 10 secondi
- Misurare il throughput

Il dataset non viene scaricato interamente.
"""

import time

from datasets import load_dataset

DATASET_NAME = "allenai/c4"
DATASET_CONFIG = "en"
DURATION_SECONDS = 10


def main():
    print("=" * 60)
    print("Exercise 02 - C4 Streaming")
    print("=" * 60)

    print(f"\nDataset: {DATASET_NAME}")
    print(f"Configuration: {DATASET_CONFIG}")
    print(f"Duration: {DURATION_SECONDS} seconds")

    # 1. Caricamento del dataset in streaming
    print("\n--- Initializing dataset streaming ---")

    dataset = load_dataset(
        DATASET_NAME,
        DATASET_CONFIG,
        split="train",
        streaming=True,
    )

    print(f"Dataset type: {type(dataset).__name__}")

    # 2. Preparazione dell'iteratore
    iterator = iter(dataset)

    print("\n--- Starting streaming benchmark ---")

    start_time = time.perf_counter()
    count = 0
    total_characters = 0

    # 3. Elaborazione progressiva
    while time.perf_counter() - start_time < DURATION_SECONDS:
        try:
            example = next(iterator)
        except StopIteration:
            print("Dataset exhausted.")
            break

        text = example.get("text", "")

        count += 1
        total_characters += len(text)

    # 4. Calcolo delle metriche
    elapsed = time.perf_counter() - start_time

    throughput = count / elapsed if elapsed > 0 else 0

    print("\n--- Benchmark results ---")
    print(f"Elapsed time:       {elapsed:.2f} seconds")
    print(f"Examples processed: {count}")
    print(f"Total characters:   {total_characters:,}")
    print(f"Throughput:         {throughput:.2f} examples/second")

    print("\n" + "=" * 60)
    print("Exercise completed successfully")
    print("=" * 60)


if __name__ == "__main__":
    main()
