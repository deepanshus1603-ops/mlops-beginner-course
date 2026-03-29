from datasets import Dataset
from transformers import (
    AutoModelForCausalLM,
    AutoTokenizer,
    TrainingArguments,
    Trainer,
    DataCollatorForLanguageModeling,
)
from peft import LoraConfig, get_peft_model, TaskType

MODEL_NAME = "sshleifer/tiny-gpt2"

examples = [
    {"text": "Instruction: What is LoRA?\nResponse: LoRA is a parameter-efficient fine-tuning method.\n"},
    {"text": "Instruction: What is full fine-tuning?\nResponse: Full fine-tuning updates all model parameters.\n"},
    {"text": "Instruction: Why use LoRA?\nResponse: LoRA reduces training cost and memory usage.\n"},
    {"text": "Instruction: What is QLoRA?\nResponse: QLoRA combines quantization with LoRA for lower memory usage.\n"},
]

dataset = Dataset.from_list(examples)

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
if tokenizer.pad_token is None:
    tokenizer.pad_token = tokenizer.eos_token

def tokenize_fn(batch):
    return tokenizer(
        batch["text"],
        truncation=True,
        padding="max_length",
        max_length=64,
    )

tokenized_dataset = dataset.map(tokenize_fn, batched=True)
tokenized_dataset = tokenized_dataset.remove_columns(["text"])

model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)

lora_config = LoraConfig(
    task_type=TaskType.CAUSAL_LM,
    r=8,
    lora_alpha=16,
    lora_dropout=0.05,
    target_modules=["c_attn"],
)

model = get_peft_model(model, lora_config)

training_args = TrainingArguments(
    output_dir="./lesson2_lora_output",
    per_device_train_batch_size=2,
    num_train_epochs=5,
    logging_steps=1,
    save_strategy="no",
    report_to="none",
)

data_collator = DataCollatorForLanguageModeling(tokenizer=tokenizer, mlm=False)

trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=tokenized_dataset,
    processing_class=tokenizer,
    data_collator=data_collator,
)

trainer.train()

model.save_pretrained("./lesson2_lora_adapter")
tokenizer.save_pretrained("./lesson2_lora_adapter")

print("Training finished. LoRA adapter saved to ./lesson2_lora_adapter")