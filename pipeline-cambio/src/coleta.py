import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

URL = "https://api.exchangerate-api.com/v4/latest/USD"

try:
    resposta = requests.get(
        URL,
        verify=False,
        timeout=10
    )

    print("Status:", resposta.status_code)
    print("Resposta:", resposta.text)

    resposta.raise_for_status()

    dados = resposta.json()

    dolar_brl = dados["rates"]["BRL"]

    print("\nCotação USD para BRL:")
    print("Dólar:", dolar_brl)

except Exception as e:
    print("Erro:", e)


import requests
import urllib3
import json

from pathlib import Path
from datetime import datetime, timezone

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

URL = "https://api.exchangerate-api.com/v4/latest/USD"
RAW_DIR = Path("pipeline-cambio/data/raw")


def coletar_cotacoes() -> dict:
    resposta = requests.get(
        URL,
        verify=False,
        timeout=10
    )

    resposta.raise_for_status()

    return resposta.json()


def salvar_raw(dados: dict) -> Path:
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    carimbo = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")

    caminho = RAW_DIR / f"cotacoes_{carimbo}.json"

    with open(caminho, "w", encoding="utf-8") as arquivo:
        json.dump(
            dados,
            arquivo,
            ensure_ascii=False,
            indent=2
        )

    return caminho


if __name__ == "__main__":
    dados = coletar_cotacoes()

    caminho = salvar_raw(dados)

    print(f"Raw salvo em: {caminho}")

    print("\nCotação USD para BRL:")
    print(dados["rates"]["BRL"])