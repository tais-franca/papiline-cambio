import sys
import logging
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

import pandas as pd
from sqlalchemy import create_engine
from pymongo import MongoClient
from pymongo.server_api import ServerApi

from config import SQLITE_URL, MONGO_URL


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

logger = logging.getLogger(__name__)


def resumir(df: pd.DataFrame) -> list:
    """Deriva um documento-resumo por moeda de destino."""

    documentos = []

    df["data_cotacao"] = pd.to_datetime(df["data_cotacao"])

    for moeda_destino, grupo in df.groupby("moeda_destino"):
        grupo = grupo.sort_values("data_cotacao")
        recente = grupo.iloc[-1]

        documentos.append({
            "moeda_origem": str(recente["moeda"]),
            "moeda_destino": str(moeda_destino),
            "ultima_cotacao": float(recente["valor_compra"]),
            "data_ultima": recente["data_cotacao"].isoformat(),
            "media_compra": float(grupo["valor_compra"].mean()),
            "maxima_periodo": float(grupo["valor_compra"].max()),
            "minima_periodo": float(grupo["valor_compra"].min()),
            "total_coletas": int(len(grupo))
        })

    return documentos


def main() -> None:
    engine = create_engine(SQLITE_URL)

    df = pd.read_sql(
        "SELECT * FROM cotacoes",
        engine
    )

    logger.info("%d linhas lidas do SQLite", len(df))

    documentos = resumir(df)

    cliente = MongoClient(
        MONGO_URL,
        server_api=ServerApi("1"),
        tls=True,
        tlsAllowInvalidCertificates=True,
        serverSelectionTimeoutMS=30000
    )

    try:
        cliente.admin.command("ping")
        logger.info("conexao com MongoDB Atlas ok")

        colecao = cliente["pipeline_cambio"]["resumo_cotacoes"]

        colecao.delete_many({})

        if documentos:
            colecao.insert_many(documentos)

        logger.info("resumo gravado: %d documentos", len(documentos))

        print("\nDocumentos gravados no MongoDB:")
        for doc in documentos:
            print(doc)

    finally:
        cliente.close()


if __name__ == "__main__":
    main()