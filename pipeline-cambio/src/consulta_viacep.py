import requests
import urllib3

# Remove o aviso de SSL inseguro (somente para testes)
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


def consultar_cep(cep: str) -> dict | None:
    """Consulta um CEP no ViaCEP. Retorna um dicionário ou None se falhar."""

    url = f"https://viacep.com.br/ws/{cep}/json/"

    try:
        # verify=False apenas para contornar problema de certificado
        resposta = requests.get(url, timeout=10, verify=False)
        resposta.raise_for_status()

        dados = resposta.json()

        if dados.get("erro"):
            print(f"[aviso] CEP {cep} não existe")
            return None

        return dados

    except requests.exceptions.Timeout:
        print(f"[erro] ViaCEP demorou demais (CEP={cep})")
        return None

    except requests.exceptions.ConnectionError as erro:
        print(f"[erro] Falha de conexão: {erro}")
        return None

    except requests.exceptions.HTTPError as erro:
        print(f"[erro] HTTP {resposta.status_code}: {erro}")
        return None

    except Exception as erro:
        print(f"[erro inesperado] {erro}")
        return None


if __name__ == "__main__":
    ceps = ["52050480", "00000000", "01310100"]

    for cep in ceps:
        endereco = consultar_cep(cep)

        if endereco:
            print(
                f"CEP: {cep} | "
                f"Logradouro: {endereco.get('logradouro')} | "
                f"Bairro: {endereco.get('bairro')} | "
                f"Cidade: {endereco.get('localidade')} | "
                f"UF: {endereco.get('uf')}"
            )