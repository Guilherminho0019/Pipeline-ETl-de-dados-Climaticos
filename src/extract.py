# Arquivo para puxar os dados da API
import requests
import os
import json


def extract_data_api(url):
    # params = {
    #     "latitude": -23.55,
    #     "longitude": -46.63,
    #     "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum,wind_speed_10m_max,relative_humidity_2m_mean",
    #     "past_days": 90,
    #     "forecast_days": 1,
    #     "timezone": "auto",
    # }
    response = requests.get(url, timeout=30)
    response.raise_for_status() # Esperar para verificar o status do retorno da API
    data = response.json()

    if not data:
        return {}

    return data