from pydantic import BaseModel

class SolarInput(BaseModel):
    irradiance: float
    temperature: float
    cloud_cover: float
    hour: float

class SolarPrediction(BaseModel):
    predicted_power_kw: float
    model_version: str