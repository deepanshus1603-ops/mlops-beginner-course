import mlflow

mlflow.set_tracking_uri("sqlite:///mlflow.db")

prompt_name = "faq-bot-prompt"

prompt_v1 = """
You are a helpful FAQ assistant.
Answer the user's question using simple beginner-friendly language.

Question: {{question}}
Answer:
""".strip()

prompt_v2 = """
You are a helpful FAQ assistant for beginners.
Answer the user's question in clear and simple language.
Keep the answer short, accurate, and easy to understand.
If the question is unclear, say what information is missing.

Question: {{question}}
Answer:
""".strip()

# Create version 1
pv1 = mlflow.genai.register_prompt(
    name=prompt_name,
    template=prompt_v1,
    commit_message="Initial FAQ prompt"
)
print(f"Created prompt version: {pv1.version}")

# Create version 2
pv2 = mlflow.genai.register_prompt(
    name=prompt_name,
    template=prompt_v2,
    commit_message="Improved clarity and beginner-friendly instructions"
)
print(f"Created prompt version: {pv2.version}")

# Use a non-reserved alias name
mlflow.genai.set_prompt_alias(
    name=prompt_name,
    alias="candidate",
    version=pv2.version
)
print(f"Set alias 'candidate' -> version {pv2.version}")

# Load prompt by version
loaded_v1 = mlflow.genai.load_prompt(f"prompts:/{prompt_name}/{pv1.version}")
print("\nLoaded V1:")
print(loaded_v1.template)

# Load prompt by alias
loaded_candidate = mlflow.genai.load_prompt(f"prompts:/{prompt_name}@candidate")
print("\nLoaded candidate:")
print(loaded_candidate.template)

# Format the prompt with a variable
formatted = loaded_candidate.format(
    question="What is MLflow used for?"
)
print("\nFormatted prompt:")
print(formatted)