import requests
import pandas as pd
import os
from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

# Path to csv file (it will be created in the folder where Airflow runs)
CSV_FILE_PATH = os.getenv("CSV_FILE_PATH", "/opt/airflow/dataset/accumulated_solar_data.csv")

def extract_real_solar_data():
    # Coordinates for Cluj-Napoca
    lat = 46.7704
    lon = 23.5914
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,direct_radiation&timezone=auto"
    response = requests.get(url)
    data = response.json()
    
    if response.status_code == 200:
        return {
            "timestamp": data['current']['time'],
            "temperatura": data['current']['temperature_2m'],
            "radiatie": data['current']['direct_radiation']
        }
    else:
        raise Exception(f"Eroare API: {response.status_code}")

def save_csv_data(ti):
    # Retrieve the previously extracted data
    new_data = ti.xcom_pull(task_ids='extract_real_solar_data')
    new_df = pd.DataFrame([new_data])
    
    # Verificăm dacă fișierul există pentru a adăuga datele fără a șterge istoricul
    if not os.path.isfile(CSV_FILE_PATH):
        new_df.to_csv(CSV_FILE_PATH, index=False)
        print(f"File created at: {CSV_FILE_PATH}")
    else:
        new_df.to_csv(CSV_FILE_PATH, mode='a', header=False, index=False)
        print(f"Data added to existing file: {CSV_FILE_PATH}")

with DAG(
    dag_id='proiect_airflow_solar_v2',
    start_date=datetime(2026, 4, 1),
    schedule_interval='@hourly',
    catchup=False
) as dag:

    task_get = PythonOperator(
        task_id='extract_real_solar_data',
        python_callable=extract_real_solar_data
    )

    task_save = PythonOperator(
        task_id='save_csv_data',
        python_callable=save_csv_data
    )

    # Flux: Extract -> Save
    task_get >> task_save