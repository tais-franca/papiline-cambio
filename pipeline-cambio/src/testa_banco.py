import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from sqlalchemy import create_engine, text
from config import SQLITE_URL


engine = create_engine(SQLITE_URL)

with engine.connect() as conexao:
    resultado = conexao.execute(text("SELECT 1")).scalar()
    print(resultado)