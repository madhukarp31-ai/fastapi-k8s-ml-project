# FastAPI is used to build APIs (like backend service)
from fastapi import FastAPI

# Used to simulate ML prediction
import random

# Create app instance
app = FastAPI()

# Simulated ML model
def predict(data: float):
    # In real case: model.predict(data)
    return {"prediction": data * random.uniform(0.8, 1.2)}

# Root endpoint (to check if service is running)
@app.get("/")
def root():
    return {"message": "ML Inference Service Running"}

# Prediction endpoint (IMPORTANT)
@app.get("/predict")
def predict_api(value: float):
    return predict(value)

# Health endpoint (used later by Kubernetes)
@app.get("/health")
def health():
    return {"status": "ok"}