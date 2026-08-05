import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

import pandas as pd
from sqlalchemy import create_engine

from config import SQLITE_URL


TRATADA = Path("pipeline-cambio/data/tratada/cotacoes.csv")
NOME_TABELA = "cotacoes"


def main() -> None:
    if not TRATADA.exists():
        raise SystemExit("Arquivo tratado não encontrado. Rode src/transforma.py antes.")

    df = pd.read_csv(TRATADA)

    print("Prévia do DataFrame:")
    print(df.head())

    print("\nTipos das colunas:")
    print(df.dtypes)

    engine = create_engine(SQLITE_URL)

    df.to_sql(
        NOME_TABELA,
        engine,
        if_exists="replace",
        index=False
    )

    conferencia = pd.read_sql(
        f"SELECT COUNT(*) AS n FROM {NOME_TABELA}",
       engine
    )

    print("\nLinhas carregadas no banco:")
    print(conferencia)


if __name__ == "__main__":
    main()