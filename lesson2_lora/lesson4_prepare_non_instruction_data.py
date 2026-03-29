import json
import re
from pathlib import Path

INPUT_FILE = "raw_domain_text.txt"
OUTPUT_FILE = "non_instruction_chunks.jsonl"


def clean_text(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def split_by_paragraph(text: str) -> list[str]:
    parts = re.split(r"\n\s*\n", text)
    chunks = [part.strip() for part in parts if len(part.strip()) >= 30]
    return chunks


def split_long_chunk(chunk: str, max_chars: int = 180) -> list[str]:
    if len(chunk) <= max_chars:
        return [chunk]

    sentences = re.split(r"(?<=[.!?])\s+", chunk)
    out = []
    current = ""

    for sentence in sentences:
        sentence = sentence.strip()
        if not sentence:
            continue

        candidate = f"{current} {sentence}".strip() if current else sentence
        if len(candidate) <= max_chars:
            current = candidate
        else:
            if current:
                out.append(current)
            current = sentence

    if current:
        out.append(current)

    return out


def build_chunks(text: str, max_chars: int = 180) -> list[str]:
    paragraph_chunks = split_by_paragraph(text)
    final_chunks = []

    for chunk in paragraph_chunks:
        final_chunks.extend(split_long_chunk(chunk, max_chars=max_chars))

    return final_chunks


def save_jsonl(chunks: list[str], output_path: str) -> None:
    with open(output_path, "w", encoding="utf-8") as f:
        for chunk in chunks:
            row = {"text": chunk}
            f.write(json.dumps(row, ensure_ascii=False) + "\n")


def main():
    raw_text = Path(INPUT_FILE).read_text(encoding="utf-8")
    cleaned = clean_text(raw_text)
    chunks = build_chunks(cleaned, max_chars=180)

    print("\nCleaned text preview:\n")
    print(cleaned[:500])

    print("\nGenerated chunks:\n")
    for i, chunk in enumerate(chunks, start=1):
        print(f"Chunk {i}: {chunk}\n")

    save_jsonl(chunks, OUTPUT_FILE)

    print(f"Saved {len(chunks)} chunks to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()