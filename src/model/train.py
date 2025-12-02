# src/model/train.py
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score
import joblib
import mlflow
import mlflow.sklearn
from pathlib import Path

# 1. Configuration (The knobs we turn)
# In a real project, these would come from a config file
N_ESTIMATORS = 100
MAX_DEPTH = 10
RANDOM_STATE = 42

def load_data():
    """Simulates loading data. In real life, this reads a CSV/DB."""
    # Generating mock data: 1000 rows, 5 features
    # This ensures your laptop doesn't sweat
    np.random.seed(RANDOM_STATE)
    X = np.random.rand(1000, 5)
    # Target: 1 if sum of features > 2.5, else 0 (Simple pattern)
    y = (np.sum(X, axis=1) > 2.5).astype(int)
    
    return pd.DataFrame(X, columns=[f"f{i}" for i in range(5)]), pd.Series(y)

def train():
    # Start MLflow Experiment
    mlflow.set_experiment("alpha_protocol_v1")
    
    with mlflow.start_run():
        print("⚡ Loading Data...")
        X, y = load_data()
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=RANDOM_STATE)
        
        print(f"🏋️ Training Random Forest (n_estimators={N_ESTIMATORS})...")
        model = RandomForestClassifier(
            n_estimators=N_ESTIMATORS, 
            max_depth=MAX_DEPTH, 
            random_state=RANDOM_STATE
        )
        model.fit(X_train, y_train)
        
        # Predictions
        preds = model.predict(X_test)
        
        # Metrics
        acc = accuracy_score(y_test, preds)
        prec = precision_score(y_test, preds)
        
        print(f"✅ Results: Accuracy={acc:.4f} | Precision={prec:.4f}")
        
        # LOGGING (The Senior Dev Part)
        # We save the params and metrics to the "Black Box" (MLflow)
        mlflow.log_param("n_estimators", N_ESTIMATORS)
        mlflow.log_param("max_depth", MAX_DEPTH)
        mlflow.log_metric("accuracy", acc)
        mlflow.log_metric("precision", prec)
        
        # Save the model file locally so the API can find it
        model_path = Path("src/model/model.pkl")
        joblib.dump(model, model_path)
        print(f"💾 Model saved to {model_path}")
        
        # Log model artifact to MLflow
        mlflow.sklearn.log_model(model, "random_forest_model")

if __name__ == "__main__":
    train()