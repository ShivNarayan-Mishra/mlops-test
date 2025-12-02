# src/api/api.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import joblib
import pandas as pd
import numpy as np
from contextlib import asynccontextmanager

# 1. Define the Input Schema (The Contract)
# We force the user to send exactly 5 numbers. 
# If they send text or missing values, FastAPI blocks them instantly.
class Payload(BaseModel):
    f0: float
    f1: float
    f2: float
    f3: float
    f4: float

# 2. Global Variables
models = {}

# 3. Lifespan Logic (The Professional Way)
# Instead of loading the model every time a user requests a prediction (slow),
# we load it ONCE when the server starts.
@asynccontextmanager
async def lifespan(app: FastAPI):
    print("⚡ Loading model...")
    try:
        # Load from the sibling folder
        models["model"] = joblib.load("src/model/model.pkl")
        print("✅ Model loaded successfully.")
    except Exception as e:
        print(f"❌ Error loading model: {e}")
        # Don't crash, but warn
    yield
    print("🛑 Shutting down...")
    models.clear()

# 4. Initialize the App
app = FastAPI(lifespan=lifespan)

@app.get("/")
def health_check():
    return {"status": "ok", "message": "Model Server is Ready"}

@app.post("/predict")
def predict(payload: Payload):
    if "model" not in models:
        raise HTTPException(status_code=500, detail="Model not loaded")
    
    # Convert incoming JSON -> DataFrame
    # We must match the column names used in training!
    data = pd.DataFrame([payload.model_dump()])
    
    # Predict
    prediction = models["model"].predict(data)
    
    # Return standard JSON
    return {
        "prediction": int(prediction[0]),
        "model_version": "v1"
    }