"""Train 3 different models on the wine quality data and compare them in MLflow."""
import warnings

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import mlflow
import mlflow.sklearn
import mlflow.xgboost
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import ElasticNet
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from xgboost import XGBRegressor

warnings.filterwarnings("ignore")

# Load the data
url = "https://raw.githubusercontent.com/mlflow/mlflow/master/tests/datasets/winequality-red.csv"
data = pd.read_csv(url, sep=";")
train, test = train_test_split(data, random_state=42)
train_x, test_x = train.drop(columns=["quality"]), test.drop(columns=["quality"])
train_y, test_y = train["quality"], test["quality"]

# The three models to compare
models = {
    "ElasticNet": ElasticNet(alpha=0.01, l1_ratio=0.2),
    "RandomForest": RandomForestRegressor(n_estimators=100, random_state=42),
    "XGBoost": XGBRegressor(n_estimators=200, max_depth=3, learning_rate=0.1),
}

mlflow.set_experiment("wine-model-comparison")

for name, model in models.items():
    with mlflow.start_run(run_name=name):
        model.fit(train_x, train_y)
        preds = model.predict(test_x)

        # Log parameters and metrics
        mlflow.log_param("model_type", name)
        mlflow.log_metric("rmse", np.sqrt(mean_squared_error(test_y, preds)))
        mlflow.log_metric("mae", mean_absolute_error(test_y, preds))
        mlflow.log_metric("r2", r2_score(test_y, preds))

        # Log a predicted-vs-actual plot
        fig, ax = plt.subplots()
        ax.scatter(test_y, preds, alpha=0.4)
        ax.set_xlabel("Actual quality")
        ax.set_ylabel("Predicted quality")
        ax.set_title(name)
        mlflow.log_figure(fig, "pred_vs_actual.png")
        plt.close(fig)

        # Log the model
        if name == "XGBoost":
            mlflow.xgboost.log_model(model, name="model")
        else:
            # We trained this model ourselves, so its tree objects are safe to save
            mlflow.sklearn.log_model(
                model, name="model", skops_trusted_types=["sklearn.tree._tree.Tree"]
            )

        print(f"{name}: R2 = {r2_score(test_y, preds):.3f}")
