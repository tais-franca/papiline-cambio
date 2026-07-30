import requests
import urllib3

# desativa apenas o aviso de SSL
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

API_KEY = 'SUA_CHAVE_AQUI'

url = 'https://api.openweathermap.org/data/2.5/weather'

resposta = requests.get(
    url,
    params={
        'q': 'Recife,BR',
        'appid': API_KEY,
        'units': 'metric',
        'lang': 'pt_br'
    },
    verify=False,   # ignora verificação do certificado
    timeout=10
)

print('Status:', resposta.status_code)
print(resposta.text)
