import mlflow
from mlflow.tracking import MlflowClient

mlflow.set_tracking_uri("sqlite:///mlflow.db")

client = MlflowClient()

model_name = "titanic-random-forest"

registered_model = client.get_registered_model(model_name)
print("Registered model:", registered_model.name)

versions = client.search_model_versions(f"name='{model_name}'")

print("\nVersions:")
for v in versions:
    print(
        f"Version={v.version}, "
        f"current_stage={v.current_stage}, "
        f"run_id={v.run_id}, "
        f"source={v.source}"
    )