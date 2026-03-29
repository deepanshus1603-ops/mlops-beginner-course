import mlflow

mlflow.set_tracking_uri("sqlite:///mlflow.db")

prompt = mlflow.genai.load_prompt("prompts:/faq-bot-prompt@candidate")

formatted_prompt = prompt.format(
    question="What is the difference between a run and an experiment in MLflow?"
)

print("Loaded prompt:")
print(prompt.template)

print("\nFormatted prompt:")
print(formatted_prompt)