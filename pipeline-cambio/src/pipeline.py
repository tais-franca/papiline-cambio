import logging
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

import pandas as pd
from sqlalchemy import create_engine

from coleta import coletar_cotacoes, salvar_raw
from transforma import (
    listar_raws,
    carregar_raw,
    transformar,
    validar
)
from config import SQLITE_URL


NOME_TABELA = "cotacoes"


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

logger = logging.getLogger(__name__)


def extract() -> None:
    caminho = salvar_raw(coletar_cotacoes())
    logger.info("raw salvo em %s", caminho)


def transform() -> pd.DataFrame:
    arquivos = listar_raws()

    logger.info("%d arquivos raw encontrados", len(arquivos))

    tabelas = []

    for caminho in arquivos:
        dados = carregar_raw(caminho)
        tabelas.append(
            transformar(dados, origem=caminho.name)
        )

    df = pd.concat(tabelas, ignore_index=True)

    validar(df)

    return df


def load(df: pd.DataFrame) -> None:
    engine = create_engine(SQLITE_URL)

    df.to_sql(
        NOME_TABELA,
        engine,
        if_exists="replace",
        index=False
    )

    total = pd.read_sql(
        f"SELECT COUNT(*) AS n FROM {NOME_TABELA}",
        engine
    )["n"][0]

    logger.info(
        "carga concluida: %d linhas",
        total
    )


def main() -> None:
    logger.info("pipeline iniciado")

    extract()

    df = transform()

    load(df)

    logger.info("pipeline concluido com sucesso")


if __name__ == "__main__":
    main()