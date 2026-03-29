import os
import mlflow
import mlflow.sklearn
import pandas as pd
import matplotlib.pyplot as plt

from mlflow.models import infer_signature
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    ConfusionMatrixDisplay,
)

mlflow.set_tracking_uri("sqlite:///mlflow.db")
mlflow.set_experiment("titanic-survival")

csv_path = "data/titanic.csv"

if not os.path.exists(csv_path):
    raise FileNotFoundError(
        f"Dataset not found at {csv_path}. Put titanic.csv inside the data folder."
    )

df = pd.read_csv(csv_path)

features = ["Pclass", "Sex", "Age", "SibSp", "Parch", "Fare", "Embarked"]
target = "Survived"

df = df.dropna(subset=[target])

X = df[features]
y = df[target]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y,
)

numeric_features = ["Pclass", "Age", "SibSp", "Parch", "Fare"]
categorical_features = ["Sex", "Embarked"]

numeric_transformer = Pipeline(
    steps=[
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ]
)

categorical_transformer = Pipeline(
    steps=[
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("onehot", OneHotEncoder(handle_unknown="ignore")),
    ]
)

preprocessor = ColumnTransformer(
    transformers=[
        ("num", numeric_transformer, numeric_features),
        ("cat", categorical_transformer, categorical_features),
    ]
)

models = {
    "logistic_regression": LogisticRegression(max_iter=300, random_state=42),
    "random_forest": RandomForestClassifier(n_estimators=100, random_state=42),
}

os.makedirs("artifacts", exist_ok=True)

for model_name, model in models.items():
    pipeline = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("model", model),
        ]
    )

    with mlflow.start_run(run_name=f"titanic-{model_name}"):
        pipeline.fit(X_train, y_train)
        preds = pipeline.predict(X_test)

        accuracy = accuracy_score(y_test, preds)
        precision = precision_score(y_test, preds, zero_division=0)
        recall = recall_score(y_test, preds, zero_division=0)
        f1 = f1_score(y_test, preds, zero_division=0)

        mlflow.log_param("dataset", "kaggle_titanic_train")
        mlflow.log_param("model_name", model_name)
        mlflow.log_param("features", ",".join(features))
        mlflow.log_param("test_size", 0.2)
        mlflow.log_param("random_state", 42)

        mlflow.log_metric("accuracy", accuracy)
        mlflow.log_metric("precision", precision)
        mlflow.log_metric("recall", recall)
        mlflow.log_metric("f1_score", f1)

        cm = confusion_matrix(y_test, preds)
        disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=["No", "Yes"])
        disp.plot()
        plt.title(f"Titanic Confusion Matrix - {model_name}")

        cm_path = f"artifacts/{model_name}_confusion_matrix.png"
        plt.savefig(cm_path, bbox_inches="tight")
        plt.close()
        mlflow.log_artifact(cm_path)

        if model_name == "random_forest":
            fitted_preprocessor = pipeline.named_steps["preprocessor"]
            fitted_model = pipeline.named_steps["model"]

            feature_names = fitted_preprocessor.get_feature_names_out()
            importances = fitted_model.feature_importances_

            importance_df = (
                pd.DataFrame(
                    {
                        "feature": feature_names,
                        "importance": importances,
                    }
                )
                .sort_values("importance", ascending=False)
                .reset_index(drop=True)
            )

            importance_csv_path = "artifacts/random_forest_feature_importance.csv"
            importance_df.to_csv(importance_csv_path, index=False)
            mlflow.log_artifact(importance_csv_path)

            top_plot_df = importance_df.head(10).sort_values("importance", ascending=True)

            plt.figure(figsize=(8, 5))
            plt.barh(top_plot_df["feature"], top_plot_df["importance"])
            plt.xlabel("Importance")
            plt.ylabel("Feature")
            plt.title("Top 10 Random Forest Feature Importances")
            plt.tight_layout()

            importance_plot_path = "artifacts/random_forest_feature_importance.png"
            plt.savefig(importance_plot_path, bbox_inches="tight")
            plt.close()
            mlflow.log_artifact(importance_plot_path)

            for i, row in importance_df.head(10).iterrows():
                safe_name = row["feature"].replace(" ", "_")
                mlflow.log_param(f"top_feature_{i + 1}", safe_name)
                mlflow.log_metric(f"importance_rank_{i + 1}", float(row["importance"]))

            print("\nTop Random Forest Features:")
            print(importance_df.head(10).to_string(index=False))

        input_example = X_test.head(3)
        pred_example = pipeline.predict(input_example)
        signature = infer_signature(input_example, pred_example)

        mlflow.sklearn.log_model(
            pipeline,
            name="model",
            signature=signature,
            input_example=input_example,
        )

        print(
            f"{model_name}: "
            f"accuracy={accuracy:.4f}, "
            f"precision={precision:.4f}, "
            f"recall={recall:.4f}, "
            f"f1_score={f1:.4f}"
        )