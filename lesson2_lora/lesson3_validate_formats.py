from datasets import load_dataset

FILES = [
    ("non_instruction_data.jsonl", {"text"}),
    ("instruction_data.jsonl", {"instruction", "output"}),
    ("preference_data.jsonl", {"prompt", "chosen", "rejected"}),
]


for filepath, required_keys in FILES:
    dataset = load_dataset("json", data_files=filepath, split="train")
    first_row = dataset[0]
    keys = set(first_row.keys())

    print(f"\nChecking: {filepath}")
    print(f"Keys found: {keys}")

    if required_keys.issubset(keys):
        print("Format looks valid.")
    else:
        print("Format is missing required keys.")
        print(f"Expected at least: {required_keys}")