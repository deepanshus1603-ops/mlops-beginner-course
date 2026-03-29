import mlflow
import mlflow.sklearn
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

mlflow.set_tracking_uri("sqlite:///mlflow.db")
mlflow.set_experiment("iris-classification")

X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

for c_value in [0.1, 1.0, 10.0]:
    with mlflow.start_run(run_name=f"iris-logreg-C-{c_value}"):
        model = LogisticRegression(C=c_value, max_iter=200)
        model.fit(X_train, y_train)

        preds = model.predict(X_test)
        acc = accuracy_score(y_test, preds)

        mlflow.log_param("model", "LogisticRegression")
        mlflow.log_param("C", c_value)
        mlflow.log_param("max_iter", 200)
        mlflow.log_metric("accuracy", acc)

        mlflow.sklearn.log_model(model, artifact_path="model")

        print(f"C={c_value}, accuracy={acc:.4f}")