"""
Exercicio 07 - Primeiros passos com MongoDB

Este script:
1. Conecta ao MongoDB Atlas
2. Insere documentos com insert_many
3. Consulta todos os documentos com find
4. Consulta com filtro por cidade
5. Consulta com operador $gte
6. Mostra a quantidade total de documentos

Observacao:
A connection string fica no config.py, nunca direto neste arquivo.
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from pymongo import MongoClient
from pymongo.server_api import ServerApi

from config import MONGO_URL


def primeiros_passos():
    cliente = MongoClient(
        MONGO_URL,
        server_api=ServerApi("1"),
        tls=True,
        tlsAllowInvalidCertificates=True,
        serverSelectionTimeoutMS=30000
    )

    try:
        cliente.admin.command("ping")
        print("Conexao com MongoDB Atlas realizada com sucesso.\n")

        banco = cliente["aula07"]
        colecao = banco["alunos"]

        documentos = [
            {
                "nome": "Ana",
                "cidade": "Recife",
                "modulos_concluidos": 2
            },
            {
                "nome": "Bruno",
                "cidade": "Olinda",
                "modulos_concluidos": 3
            },
            {
                "nome": "Carla",
                "cidade": "Recife",
                "modulos_concluidos": 1,
                "bolsista": True
            },
            {
                "nome": "Diego",
                "cidade": "Caruaru",
                "modulos_concluidos": 3
            }
        ]

        resultado = colecao.insert_many(documentos)

        print(f"{len(resultado.inserted_ids)} documentos inseridos.")
        print("Abra o Browse Collections no Atlas e confira.\n")

        print("--- Todos os documentos ---")
        for doc in colecao.find():
            print(doc)

        print("\n--- So quem e de Recife ---")
        for doc in colecao.find({"cidade": "Recife"}):
            print(f'{doc["nome"]} - {doc["cidade"]}')

        print("\n--- Quem ja concluiu 2 modulos ou mais ---")
        for doc in colecao.find({"modulos_concluidos": {"$gte": 2}}):
            print(f'{doc["nome"]} - {doc["modulos_concluidos"]} modulos')

        total = colecao.count_documents({})
        print(f"\nTotal de documentos na colecao: {total}")

    finally:
        cliente.close()


if __name__ == "__main__":
    primeiros_passos()