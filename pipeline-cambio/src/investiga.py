import json
from pathlib import Path

RAW_DIR = Path("pipeline-cambio/data/raw")

arquivos = sorted(RAW_DIR.glob("cotacoes_*.json"))

print("Pasta procurada:")
print(RAW_DIR.resolve())

print("\nArquivos encontrados:")
print(arquivos)

if not arquivos:
    print("\nNenhum arquivo encontrado.")
    print("Verifique se existem arquivos .json em:")
    print(RAW_DIR.resolve())
    exit()

with open(arquivos[-1], encoding="utf-8") as f:
    dados = json.load(f)

print("\nTipo dos dados:")
print(type(dados))

print("\nChaves do JSON:")
print(dados.keys())

print("\nConteúdo completo:")
print(dados)

print("\nCotação USD para BRL:")

if "USDBRL" in dados:
    print(dados["USDBRL"]["bid"])
elif "rates" in dados and "BRL" in dados["rates"]:
    print(dados["rates"]["BRL"])
else:
    print("Não encontrei USDBRL nem rates['BRL'] no JSON.")