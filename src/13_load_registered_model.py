import mlflow
import pandas as pd
from mlflow.tracking import MlflowClient

mlflow.set_tracking_uri("sqlite:///mlflow.db")

client = MlflowClient()
model_name = "titanic-random-forest"
model_version = "2"   # use the version you want

mv = client.get_model_version(model_name, model_version)
run_id = mv.run_id

model_uri = f"runs:/{run_id}/model"
print("Loading from:", model_uri)

model = mlflow.pyfunc.load_model(model_uri)

sample = pd.DataFrame([
    {
        "Pclass": 3,
        "Sex": "male",
        "Age": 22.0,
        "SibSp": 1,
        "Parch": 0,
        "Fare": 7.25,
        "Embarked": "S"
    }
])

pred = model.predict(sample)

print("Prediction:", pred[0])
print("Meaning:", "Survived" if pred[0] == 1 else "Did not survive")