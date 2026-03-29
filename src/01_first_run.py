import mlflow

mlflow.set_tracking_uri("sqlite:///mlflow.db")
mlflow.set_experiment("beginner-demo")

with mlflow.start_run(run_name="second-run"):
    mlflow.log_param("learning_rate", 0.1)
    mlflow.log_param("epochs", 20)
    mlflow.log_metric("accuracy", 0.91)

print("Second run logged successfully")