import mlflow
from mlflow.tracking import MlflowClient

mlflow.set_tracking_uri("sqlite:///mlflow.db")

client = MlflowClient()

model_name = "titanic-random-forest"

experiment = client.get_experiment_by_name("titanic-survival")
if experiment is None:
    raise ValueError("Experiment 'titanic-survival' not found.")

runs = client.search_runs(
    experiment_ids=[experiment.experiment_id],
    filter_string="params.model_name = 'random_forest'",
    order_by=["attributes.start_time DESC"],
    max_results=1,
)

if not runs:
    raise ValueError("No random_forest run found in 'titanic-survival'.")

latest_run = runs[0]
run_id = latest_run.info.run_id
model_uri = f"runs:/{run_id}/model"

print("Latest run ID:", run_id)
print("Model URI:", model_uri)

try:
    client.get_registered_model(model_name)
    print(f"Registered model '{model_name}' already exists.")
except Exception:
    client.create_registered_model(model_name)
    print(f"Created registered model '{model_name}'.")

new_version = client.create_model_version(
    name=model_name,
    source=model_uri,
    run_id=run_id,
)

print(f"Created model version: {new_version.version}")