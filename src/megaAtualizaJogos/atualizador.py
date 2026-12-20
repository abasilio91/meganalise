import json
import math
import sqlite3
from contextlib import closing
from datetime import datetime
from pathlib import Path
from typing import Callable
from urllib.request import Request, urlopen

import pandas as pd


URL_CAIXA = "https://servicebus2.caixa.gov.br/portaldeloterias/api/megasena"
TIMEOUT_SEGUNDOS = 30
COLUNAS_DATAFRAME = [
    "id_sorteio",
    "data_sorteio",
    "numero1",
    "numero2",
    "numero3",
    "numero4",
    "numero5",
    "numero6",
    "sorteio_concatenado",
    "indicador_vencedor",
    "valor_premio",
]
RAIZ_PROJETO = Path(__file__).resolve().parents[2]
CAMINHO_BANCO = RAIZ_PROJETO / "database" / "meganalise.db"
CAMINHO_ESQUEMA = RAIZ_PROJETO / "database" / "sql" / "cria_tabela.sql"


def fetch_concurso(numero: int | None = None) -> dict:
    url = URL_CAIXA if numero is None else f"{URL_CAIXA}/{numero}"
    requisicao = Request(
        url,
        headers={
            "Accept": "application/json",
            "User-Agent": "megaAtualizaJogos/1.0",
        },
    )
    with urlopen(requisicao, timeout=TIMEOUT_SEGUNDOS) as resposta:
        conteudo = resposta.read().decode("utf-8")

    dados = json.loads(conteudo)
    if not isinstance(dados, dict):
        raise ValueError("A resposta da API da CAIXA não é um objeto JSON.")
    return dados


def normalizar_concurso(dados: dict) -> dict:
    try:
        numero_concurso = int(dados["numero"])
        if numero_concurso < 1:
            raise ValueError("O número do concurso deve ser positivo.")

        data_sorteio = datetime.strptime(
            dados["dataApuracao"], "%d/%m/%Y"
        ).date().isoformat()

        dezenas_originais = dados["listaDezenas"]
        dezenas = [int(dezena) for dezena in dezenas_originais]
        if (
            len(dezenas) != 6
            or len(set(dezenas)) != 6
            or any(dezena < 1 or dezena > 60 for dezena in dezenas)
        ):
            raise ValueError("O concurso deve conter seis dezenas distintas entre 1 e 60.")

        faixas = dados["listaRateioPremio"]
        faixa_principal = next(
            (faixa for faixa in faixas if int(faixa["faixa"]) == 1),
            None,
        )
        if faixa_principal is None:
            raise ValueError("A resposta não contém a faixa principal do prêmio.")

        ganhadores = int(faixa_principal["numeroDeGanhadores"])
        valor_premio = float(faixa_principal["valorPremio"])
        if ganhadores < 0 or not math.isfinite(valor_premio) or valor_premio < 0:
            raise ValueError("A resposta contém dados inválidos de premiação.")
    except (KeyError, TypeError, OverflowError) as erro:
        raise ValueError("A resposta da CAIXA não contém os dados esperados.") from erro

    dezenas_ordenadas = sorted(dezenas)
    return {
        "id_sorteio": numero_concurso,
        "data_sorteio": data_sorteio,
        **{
            f"numero{indice}": dezena
            for indice, dezena in enumerate(dezenas_ordenadas, start=1)
        },
        "sorteio_concatenado": " ".join(
            f"{dezena:02d}" for dezena in dezenas_ordenadas
        ),
        "indicador_vencedor": "S" if ganhadores > 0 else "N",
        "valor_premio": valor_premio,
    }


def criar_dataframe(concursos: list[dict]) -> pd.DataFrame:
    return pd.DataFrame.from_records(concursos, columns=COLUNAS_DATAFRAME)


def _garantir_esquema(caminho_banco: Path) -> None:
    esquema = CAMINHO_ESQUEMA.read_text(encoding="utf-8")
    with closing(sqlite3.connect(caminho_banco)) as conexao, conexao:
        conexao.executescript(esquema)


def _concursos_existentes(caminho_banco: Path) -> set[int]:
    with closing(sqlite3.connect(caminho_banco)) as conexao:
        return {
            int(linha[0])
            for linha in conexao.execute("SELECT id_sorteio FROM sorteio")
        }


def _salvar_dataframe(dataframe: pd.DataFrame, caminho_banco: Path) -> None:
    if dataframe.empty:
        return

    valores = []
    for linha in dataframe.itertuples(index=False, name=None):
        valores.append(
            (
                int(linha[0]),
                str(linha[1]),
                *(int(dezena) for dezena in linha[2:8]),
                str(linha[8]),
                str(linha[9]),
                float(linha[10]),
            )
        )

    with closing(sqlite3.connect(caminho_banco)) as conexao, conexao:
        conexao.executemany(
            """INSERT OR IGNORE INTO sorteio
            (id_sorteio, data_sorteio, numero1, numero2, numero3,
             numero4, numero5, numero6, sorteio_concatenado,
             indicador_vencedor, valor_premio)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            valores,
        )


def atualizar_jogos(
    caminho_banco: Path = CAMINHO_BANCO,
    buscar: Callable[[int | None], dict] = fetch_concurso,
) -> pd.DataFrame:
    caminho_banco = Path(caminho_banco)
    _garantir_esquema(caminho_banco)
    existentes = _concursos_existentes(caminho_banco)

    ultimo_concurso = normalizar_concurso(buscar(None))
    numero_mais_recente = ultimo_concurso["id_sorteio"]
    concursos_novos = []

    for numero in range(1, numero_mais_recente + 1):
        if numero in existentes:
            continue
        if numero == numero_mais_recente:
            concurso = ultimo_concurso
        else:
            concurso = normalizar_concurso(buscar(numero))
            if concurso["id_sorteio"] != numero:
                raise ValueError(
                    f"A CAIXA retornou o concurso {concurso['id_sorteio']} "
                    f"ao solicitar o concurso {numero}."
                )
        concursos_novos.append(concurso)

    dataframe = criar_dataframe(concursos_novos)
    _salvar_dataframe(dataframe, caminho_banco)
    return dataframe


def main() -> None:
    dataframe = atualizar_jogos()
    print(f"{len(dataframe)} concursos novos registrados em {CAMINHO_BANCO}.")
