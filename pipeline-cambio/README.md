# pipeline-cambio

Pipeline de dados desenvolvido para o Módulo 3 do programa NExT Dados 2026.1 (CESAR School).

O projeto implementa um fluxo completo de ETL (Extract, Transform and Load) para cotações de câmbio, realizando a coleta de dados via ExchangeRate-API, armazenamento da camada raw em arquivos JSON, transformação e validação dos dados com Pandas, carga em banco SQLite e geração de documentos analíticos no MongoDB Atlas.

## Arquitetura

diagrama_arquitetura.png

## Fluxo do Pipeline

1. **Extract**
   - Consome dados da ExchangeRate-API.
   - Armazena os dados brutos na camada `data/raw`.

2. **Transform**
   - Realiza limpeza, tipagem e validação dos dados.
   - Gera arquivos tratados em `data/tratada`.

3. **Load**
   - Carrega os dados estruturados em banco SQLite.
   - Gera resumos e documentos no MongoDB Atlas.

## Tecnologias Utilizadas

- Python 3.13
- Pandas
- SQLAlchemy
- SQLite
- MongoDB Atlas
- PyMongo
- Requests
- Git e GitHub

## Estrutura do Projeto

```text
pipeline-cambio/
├── data/
│   ├── raw/
│   ├── tratada/
│   └── database/
├── src/
│   ├── coleta.py
│   ├── investiga.py
│   ├── transforma.py
│   ├── carga_cotacoes.py
│   ├── carga_mongo.py
│   ├── mongo_conexao.py
│   └── pipeline.py
├── config.py
├── requirements.txt
├── diagrama_arquitetura.png
└── README.md

