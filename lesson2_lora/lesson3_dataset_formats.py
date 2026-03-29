import json
from datasets import load_dataset

NON_INSTRUCTION_FILE = "non_instruction_data.jsonl"
INSTRUCTION_FILE = "instruction_data.jsonl"
PREFERENCE_FILE = "preference_data.jsonl"


def print_section(title: str):
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)


def load_jsonl_dataset(filepath: str):
    dataset = load_dataset("json", data_files=filepath, split="train")
    return dataset


def detect_format(example: dict) -> str:
    keys = set(example.keys())

    if {"text"} <= keys:
        return "non-instruction"
    if {"instruction", "output"} <= keys:
        return "instruction"
    if {"prompt", "chosen", "rejected"} <= keys:
        return "preference"
    return "unknown"


def format_non_instruction(example: dict) -> str:
    return example["text"]


def format_instruction(example: dict) -> str:
    instruction = example.get("instruction", "").strip()
    input_text = example.get("input", "").strip()
    output = example.get("output", "").strip()

    if input_text:
        return f"Instruction: {instruction}\nInput: {input_text}\nResponse: {output}"
    return f"Instruction: {instruction}\nResponse: {output}"


def format_preference(example: dict) -> dict:
    prompt = example["prompt"].strip()
    chosen = example["chosen"].strip()
    rejected = example["rejected"].strip()

    return {
        "prompt": prompt,
        "chosen_formatted": f"Instruction: {prompt}\nResponse: {chosen}",
        "rejected_formatted": f"Instruction: {prompt}\nResponse: {rejected}",
    }


def preview_dataset(name: str, dataset):
    print_section(f"{name} preview")
    print(f"Rows: {len(dataset)}")
    print(f"Columns: {dataset.column_names}")
    print("\nFirst row:")
    print(dataset[0])
    print(f"\nDetected format: {detect_format(dataset[0])}")


def main():
    non_instruction_ds = load_jsonl_dataset(NON_INSTRUCTION_FILE)
    instruction_ds = load_jsonl_dataset(INSTRUCTION_FILE)
    preference_ds = load_jsonl_dataset(PREFERENCE_FILE)

    preview_dataset("Non-instruction dataset", non_instruction_ds)
    preview_dataset("Instruction dataset", instruction_ds)
    preview_dataset("Preference dataset", preference_ds)

    print_section("Formatted non-instruction examples")
    for i, row in enumerate(non_instruction_ds):
        print(f"\nExample {i + 1}")
        print(format_non_instruction(row))

    print_section("Formatted instruction examples")
    for i, row in enumerate(instruction_ds):
        print(f"\nExample {i + 1}")
        print(format_instruction(row))

    print_section("Formatted preference examples")
    for i, row in enumerate(preference_ds):
        formatted = format_preference(row)
        print(f"\nExample {i + 1}")
        print("Prompt:")
        print(formatted["prompt"])
        print("\nChosen version:")
        print(formatted["chosen_formatted"])
        print("\nRejected version:")
        print(formatted["rejected_formatted"])


if __name__ == "__main__":
    main()