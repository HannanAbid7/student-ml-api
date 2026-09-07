import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="student-ml-api")

class PredictionInput(BaseModel):
    value: float | int

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "application": "student-ml-api",
        "version": "1.1.0",
        "model_version": "model-1"
    }

@app.post("/predict")
def predict(data: PredictionInput):
    return {
        "input": data.value,
        "prediction": data.value * 2
    }

if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=5000, reload=False)