# Arquivo para puxar os dados da API
import requests
import os
import json


def extract_data_api(url):
    response = requests.get(url, timeout=30)
    response.raise_for_status() # Esperar para verificar o status do retorno da API
    data = response.json()

    if not data:
        return {}

    return data