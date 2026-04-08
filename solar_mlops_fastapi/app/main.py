import os
from dotenv import load_dotenv
import pandas as pd
from fastapi import FastAPI, HTTPException
from .schemas import SolarInput, SolarPrediction
from .predictor import model_handler
from contextlib import asynccontextmanager

# Load environment variables from .env file
load_dotenv()

CSV_PATH = os.getenv("CSV_FILE_PATH_FASTAPI")

# To run this FastAPI application:
# 1. Ensure dependencies are installed: pip install fastapi uvicorn python-dotenv joblib
# 2. Set the MODEL_PATH environment variable if needed (default: ../models/xgboost_solar_model.pkl)
# 3. Run the server: uvicorn app.main:app --reload
# 4. Access the API at http://127.0.0.1:8000
# 5. View interactive API docs at http://127.0.0.1:8000/docs

@asynccontextmanager
async def contextmanager_lifespan(app: FastAPI):
    # Code that runs at application startup
    try:
        model_handler.load_model()
        print("🚀 Model loaded successfully!")
    except Exception as e:
        print(f"❌ Error loading model: {e}")
    yield
    # Code that runs on shutdown (cleanup resources if needed)

app = FastAPI(title="Solar Power Prediction Service", lifespan=contextmanager_lifespan)

@app.get("/")
def read_root():
    return {"message": "Solar MLOps API is running"}

@app.post("/predict", response_model=SolarPrediction)
def get_prediction(payload: SolarInput):
    if model_handler.model is None:
        raise HTTPException(status_code=503, detail="Model is not loaded")
    
    prediction_value = model_handler.predict(payload)
    
    return {
        "predicted_power_kw": prediction_value,
        "model_version": "v1.0.0" # You can retrieve from the file name
    }

@app.get("/stats")
def get_solar_stats():
    if not CSV_PATH or not os.path.exists(CSV_PATH):
        return {"error": f"File not found at path: {CSV_PATH}"}
    
    df = pd.read_csv(CSV_PATH)
    return {"total_rows": len(df)}