from datasets import load_dataset

INSTRUCTION_FILE = "instruction_data.jsonl"


def format_instruction(example: dict) -> dict:
    instruction = example.get("instruction", "").strip()
    input_text = example.get("input", "").strip()
    output = example.get("output", "").strip()

    if input_text:
        text = f"Instruction: {instruction}\nInput: {input_text}\nResponse: {output}"
    else:
        text = f"Instruction: {instruction}\nResponse: {output}"

    return {"text": text}


dataset = load_dataset("json", data_files=INSTRUCTION_FILE, split="train")
formatted_dataset = dataset.map(format_instruction)

print("Original row:")
print(dataset[0])

print("\nTraining-ready row:")
print(formatted_dataset[0])