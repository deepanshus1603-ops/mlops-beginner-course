import os
import mlflow
from openai import OpenAI

mlflow.set_tracking_uri("sqlite:///mlflow.db")
mlflow.set_experiment("genai-faq-bot")

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("OPENAI_API_KEY is not set in the environment.")

client = OpenAI(api_key=api_key)

prompt = mlflow.genai.load_prompt("prompts:/faq-bot-prompt@candidate")

formatted_prompt = prompt.format(
    question="What is the difference between a run and an experiment in MLflow?"
)

print("Sending prompt to OpenAI...\n")
print(formatted_prompt)
print("\n--- Response ---\n")

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "user", "content": formatted_prompt}
    ],
    temperature=0.2,
)

answer = response.choices[0].message.content
print(answer)