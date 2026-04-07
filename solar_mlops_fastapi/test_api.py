import requests
import json
import time

def test_solar_prediction():
    # Local URL where FastAPI runs (default uvicorn)
    url = "http://127.0.0.1:8000/predict"
    
    # Simulate data coming from sensors
    payload = {
        "irradiance": 850.5,
        "temperature": 25.4,
        "cloud_cover": 0.19,
        "hour": 11.0
    }
    
    print(f"🚀 Sending data to API: {payload}")
    
    try:
        response = requests.post(url, json=payload)
        
        # Check if the request was successful
        if response.status_code == 200:
            result = response.json()
            print("✅ Prediction received successfully!")
            print(f"📊 Estimated power: {result['predicted_power_kw']:.2f} kW")
            print(f"🆔 Model version: {result['model_version']}")
        else:
            print(f"❌ API Error: Code {response.status_code}")
            print(response.text)
            
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to API. Make sure uvicorn is running!")

if __name__ == "__main__":
    test_solar_prediction()