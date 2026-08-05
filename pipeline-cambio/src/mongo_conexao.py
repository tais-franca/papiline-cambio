import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from pymongo import MongoClient
from pymongo.server_api import ServerApi

from config import MONGO_URL


cliente = MongoClient(
    MONGO_URL,
    server_api=ServerApi("1"),
    tls=True,
    tlsAllowInvalidCertificates=True,
    serverSelectionTimeoutMS=30000
)

try:
    cliente.admin.command("ping")
    print("MongoDB conectado com sucesso!")

    banco = cliente["pipeline_cambio"]
    colecao = banco["teste"]

    resultado = colecao.insert_one({
        "quem": "Tais",
        "aula": 7,
        "mensagem": "primeiro documento na nuvem"
    })

    print(f"Documento inserido com _id = {resultado.inserted_id}")

finally:
    cliente.close()