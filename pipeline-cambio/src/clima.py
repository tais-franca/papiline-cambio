import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))

import requests
import urllib3
from config import OPENWEATHER_API_KEY

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

url = 'https://api.openweathermap.org/data/2.5/weather'

params = {
    'q': 'Recife,BR',
    'appid': OPENWEATHER_API_KEY,
    'units': 'metric',
    'lang': 'pt_br'
}

resposta = requests.get(
    url,
    params=params,
    verify=False,
    timeout=10
)

print('Status:', resposta.status_code)
print(resposta.text)