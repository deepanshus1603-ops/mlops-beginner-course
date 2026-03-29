from datasets import load_dataset

PREFERENCE_FILE = "preference_data.jsonl"


def format_preference(example: dict) -> dict:
    return {
        "prompt": example["prompt"].strip(),
        "chosen": example["chosen"].strip(),
        "rejected": example["rejected"].strip(),
    }


dataset = load_dataset("json", data_files=PREFERENCE_FILE, split="train")
formatted_dataset = dataset.map(format_preference)

print("Original row:")
print(dataset[0])

print("\nDPO-ready row:")
print(formatted_dataset[0])