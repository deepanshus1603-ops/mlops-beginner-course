import mlflow

mlflow.set_tracking_uri("sqlite:///mlflow.db")
mlflow.set_experiment("beginner-demo")

with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("This is my first MLflow artifact.")

with mlflow.start_run(run_name="artifact-demo"):
    mlflow.log_param("model_type", "demo")
    mlflow.log_metric("f1_score", 0.78)
    mlflow.log_artifact("notes.txt")

print("Artifact logged successfully")