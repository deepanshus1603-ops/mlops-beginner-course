from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import LoraConfig, get_peft_model, TaskType

MODEL_NAME = "sshleifer/tiny-gpt2"

def count_parameters(model):
    total = sum(p.numel() for p in model.parameters())
    trainable = sum(p.numel() for p in model.parameters() if p.requires_grad)
    pct = 100 * trainable / total
    return total, trainable, pct

print("Loading base model...")
model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

if tokenizer.pad_token is None:
    tokenizer.pad_token = tokenizer.eos_token

print("\n=== Full Fine-Tuning view ===")
total, trainable, pct = count_parameters(model)
print(f"Total params:      {total:,}")
print(f"Trainable params:  {trainable:,}")
print(f"Trainable %:       {pct:.2f}%")

print("\nConverting model to LoRA...")
lora_config = LoraConfig(
    task_type=TaskType.CAUSAL_LM,
    r=8,
    lora_alpha=16,
    lora_dropout=0.05,
    target_modules=["c_attn"],
)

lora_model = get_peft_model(model, lora_config)

print("\n=== LoRA view ===")
total, trainable, pct = count_parameters(lora_model)
print(f"Total params:      {total:,}")
print(f"Trainable params:  {trainable:,}")
print(f"Trainable %:       {pct:.4f}%")