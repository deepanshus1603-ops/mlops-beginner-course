import mlflow
import pandas as pd
from mlflow.tracking import MlflowClient

mlflow.set_tracking_uri("sqlite:///mlflow.db")

client = MlflowClient()
model_name = "titanic-random-forest"

versions = client.search_model_versions(f"name='{model_name}'")
if not versions:
    raise ValueError(f"No versions found for model '{model_name}'.")

latest_version = max(versions, key=lambda v: int(v.version))
run_id = latest_version.run_id
model_uri = f"runs:/{run_id}/model"

print("Model name:", model_name)
print("Latest version:", latest_version.version)
print("Run ID:", run_id)
print("Loading from:", model_uri)

model = mlflow.pyfunc.load_model(model_uri)

sample = pd.DataFrame([
    {
        "Pclass": 1,
        "Sex": "female",
        "Age": 35.0,
        "SibSp": 1,
        "Parch": 0,
        "Fare": 53.1,
        "Embarked": "S"
    }
])

pred = model.predict(sample)[0]

print("Prediction:", pred)
print("Meaning:", "Survived" if pred == 1 else "Did not survive")