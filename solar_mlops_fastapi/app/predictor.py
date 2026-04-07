import joblib
import os
from dotenv import load_dotenv

load_dotenv()

class ModelHandler:
    def __init__(self):
        self.model = None
        # Path to the shared folder where the model is stored
        self.model_path = os.getenv("MODEL_PATH", "../models/xgboost_solar_model.pkl")

    def load_model(self):
        if not os.path.exists(self.model_path):
            raise FileNotFoundError(f"Model not found at: {self.model_path}")
        self.model = joblib.load(self.model_path)

    def predict(self, data):
        # Here you transform the Pydantic object into the format accepted by the model (e.g., DataFrame)
        input_data = [[data.irradiance, data.temperature, data.cloud_cover, data.hour]]
        prediction = self.model.predict(input_data)
        return float(prediction[0])

model_handler = ModelHandler()