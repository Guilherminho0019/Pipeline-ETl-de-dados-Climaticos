# Arquivo para puxar os dados da API
import requests
import os
import json
from pathlib import Path

# Abrir json
BASE_DIR = Path(__file__).resolve().parent.parent
data_dir = BASE_DIR / "data"
arq_json = data_dir / "capital-list.json"

with open(arq_json, "r", encoding="utf-8") as r:
    data = json.load(r)


# Criar a string com as latitudes e longitudes dos locais das capitais
str_lat = ','.join(str(round(x['latitude'],2)) for x in data)
str_long = ','.join(str(round(x['longitude'],2)) for x in data)


params = {
    "latitude":str_lat,
    "longitude": str_long,
    "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum,wind_speed_10m_max",
    "hourly": "temperature_2m,precipitation,wind_speed_10m,relative_humidity_2m",
    "forecast_days": 1,
    "timezone": "America/Sao_Paulo",
}

def extract_data_api():
    response = requests.get("https://api.open-meteo.com/v1/forecast", params=params,timeout=30)
    response.raise_for_status() # Esperar para verificar o status do retorno da API
    data = response.json()

    if not data:
        return {}

    return data


data_new_json = extract_data_api()

new_json = data_dir / 'total-climat-data-json.json'
with open(new_json, 'w', encoding='UTF-8') as w:
    json.dump(data_new_json, w, ensure_ascii=False, indent=4)