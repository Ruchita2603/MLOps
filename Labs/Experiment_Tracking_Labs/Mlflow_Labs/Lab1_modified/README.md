# MLflow Lab 1 – Modified

## What I changed
- Added `train_compare.py`, which trains three models (ElasticNet, Random Forest, XGBoost) and compares them in MLflow.
- Each run logs a predicted-vs-actual plot.

## Prerequisites
- Python 3.10+
- Mac only: `brew install libomp` (for XGBoost)

## Setup
```bash
python3 -m venv mlflowenv
source mlflowenv/bin/activate
pip install -r requirements.txt
```

## Run
```bash
python train_compare.py
mlflow ui --port 5001
```
Open http://localhost:5001 and go to the **wine-model-comparison** experiment.

## Successful run
```
ElasticNet: R2 = 0.341
RandomForest: R2 = 0.504
XGBoost: R2 = 0.405
```

![Compare runs](images/compare_runs.png)
![Random Forest plot](images/rf_plot.png)
