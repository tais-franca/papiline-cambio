# src/transforma.py: etapa T do pipeline

import json
import logging
from pathlib import Path

import pandas as pd


RAW_DIR = Path("pipeline-cambio/data/raw")
TRATADA_DIR = Path("pipeline-cambio/data/tratada")


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

logger = logging.getLogger(__name__)


def listar_raws() -> list:
    return sorted(RAW_DIR.glob("cotacoes_*.json"))


def carregar_raw(caminho: Path) -> dict:
    with open(caminho, encoding="utf-8") as arq:
        return json.load(arq)


def transformar(dados: dict, origem: str) -> pd.DataFrame:
    """Transforma o JSON da API ExchangeRate em DataFrame limpo e tipado."""

    moedas_desejadas = ["BRL", "EUR"]

    registros = []

    for moeda_destino in moedas_desejadas:
        registros.append({
            "moeda": dados["base"],
            "moeda_destino": moeda_destino,
            "valor_compra": dados["rates"][moeda_destino],
            "data_cotacao": dados["date"],
            "time_last_updated": dados["time_last_updated"],
            "arquivo_origem": origem
        })

    df = pd.DataFrame(registros)

    df["valor_compra"] = df["valor_compra"].astype(float)
    df["data_cotacao"] = pd.to_datetime(df["data_cotacao"])

    return df


def validar(df: pd.DataFrame) -> None:
    """Barra dado ruim. Levanta ValueError se algo não fizer sentido."""

    obrigatorias = [
        "moeda",
        "moeda_destino",
        "valor_compra",
        "data_cotacao"
    ]

    for coluna in obrigatorias:
        if coluna not in df.columns:
            raise ValueError(f"coluna ausente: {coluna}")

        if df[coluna].isna().any():
            raise ValueError(f"coluna com nulo: {coluna}")

    if (df["valor_compra"] <= 0).any():
        raise ValueError("cotação <= 0: dado suspeito, carga abortada")

    logger.info("validação ok: %d linhas íntegras", len(df))


if __name__ == "__main__":
    arquivos = listar_raws()

    if not arquivos:
        raise SystemExit("nenhum raw: rode src/coleta.py antes")

    logger.info("%d arquivos raw encontrados", len(arquivos))

    tabelas = []

    for caminho in arquivos:
        dados = carregar_raw(caminho)
        tabelas.append(transformar(dados, origem=caminho.name))

    df = pd.concat(tabelas, ignore_index=True)

    validar(df)

    TRATADA_DIR.mkdir(parents=True, exist_ok=True)

    df.to_csv(
        TRATADA_DIR / "cotacoes.csv",
        index=False
    )

    logger.info("tratada gravada (%d linhas)", len(df))

    print(df.head())