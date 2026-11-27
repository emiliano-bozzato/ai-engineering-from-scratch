"""
Exercise 01 - GLUE / MRPC Dataset

Obiettivo:
- Caricare il dataset GLUE con configurazione MRPC
- Esaminare la struttura del dataset
- Visualizzare i primi 5 esempi
"""

from datasets import load_dataset


def main():
    print("=" * 60)
    print("Exercise 01 - GLUE / MRPC")
    print("=" * 60)

    # 1. Caricamento del dataset
    print("\n--- Loading dataset ---")

    dataset = load_dataset("nyu-mll/glue", "mrpc")

    # 2. Visualizzazione della struttura
    print("\n--- Dataset structure ---")
    print(dataset)

    # 3. Visualizzazione delle caratteristiche
    print("\n--- Dataset features ---")
    print(dataset["train"].features)

    # 4. Visualizzazione dei primi 5 esempi
    print("\n--- First 5 examples ---")

    for i, example in enumerate(dataset["train"].select(range(5))):
        print(f"\nExample {i + 1}")
        print(f"Sentence 1: {example['sentence1']}")
        print(f"Sentence 2: {example['sentence2']}")
        print(f"Label:      {example['label']}")
        print(f"Index:      {example['idx']}")

    print("\n" + "=" * 60)
    print("Exercise completed successfully")
    print("=" * 60)


if __name__ == "__main__":
    main()
