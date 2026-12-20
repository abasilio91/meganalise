import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from megaAtualizaJogos.atualizador import (
    COLUNAS_DATAFRAME,
    atualizar_jogos,
    criar_dataframe,
    normalizar_concurso,
)


def criar_payload(numero, dezenas, ganhadores=0, premio=0.0):
    return {
        "numero": numero,
        "dataApuracao": "01/02/2024",
        "listaDezenas": [f"{dezena:02d}" for dezena in dezenas],
        "listaRateioPremio": [
            {
                "faixa": 1,
                "numeroDeGanhadores": ganhadores,
                "valorPremio": premio,
            }
        ],
    }


class NormalizarConcursoTests(unittest.TestCase):
    def test_normaliza_resultado_e_preserva_dezenas_na_string(self):
        resultado = normalizar_concurso(
            criar_payload(15, [1, 3, 5, 7, 9, 11], ganhadores=2, premio=1250.5)
        )

        self.assertEqual(resultado["id_sorteio"], 15)
        self.assertEqual(resultado["data_sorteio"], "2024-02-01")
        self.assertEqual(
            [resultado[f"numero{i}"] for i in range(1, 7)],
            [1, 3, 5, 7, 9, 11],
        )
        self.assertEqual(resultado["sorteio_concatenado"], "01 03 05 07 09 11")
        self.assertEqual(resultado["indicador_vencedor"], "S")
        self.assertEqual(resultado["valor_premio"], 1250.5)

    def test_rejeita_concurso_com_dezenas_repetidas(self):
        with self.assertRaisesRegex(ValueError, "seis dezenas distintas"):
            normalizar_concurso(criar_payload(15, [1, 1, 5, 7, 9, 11]))

    def test_indica_quando_a_faixa_principal_nao_teve_ganhador(self):
        resultado = normalizar_concurso(criar_payload(15, [1, 3, 5, 7, 9, 11]))

        self.assertEqual(resultado["indicador_vencedor"], "N")
        self.assertEqual(resultado["valor_premio"], 0)

    def test_dataframe_tem_colunas_do_esquema_e_colunas_discretas(self):
        dataframe = criar_dataframe(
            [normalizar_concurso(criar_payload(15, [1, 3, 5, 7, 9, 11]))]
        )

        self.assertEqual(list(dataframe.columns), COLUNAS_DATAFRAME)
        self.assertEqual(dataframe.loc[0, "numero1"], 1)
        self.assertEqual(dataframe.loc[0, "numero6"], 11)


class AtualizarJogosIntegrationTests(unittest.TestCase):
    def test_importa_apenas_concursos_ausentes_e_nao_duplica(self):
        with tempfile.TemporaryDirectory() as diretorio:
            caminho_banco = Path(diretorio) / "meganalise.db"
            caminho_esquema = (
                Path(__file__).resolve().parents[2]
                / "database"
                / "sql"
                / "cria_tabela.sql"
            )
            with closing(sqlite3.connect(caminho_banco)) as conexao, conexao:
                conexao.executescript(caminho_esquema.read_text(encoding="utf-8"))
                conexao.execute(
                    """INSERT INTO sorteio
                    (id_sorteio, data_sorteio, numero1, numero2, numero3,
                     numero4, numero5, numero6, sorteio_concatenado,
                     indicador_vencedor, valor_premio)
                    VALUES (1, '2024-01-01', 1, 2, 3, 4, 5, 6,
                            '01 02 03 04 05 06', 'N', 0)"""
                )

            payloads = {
                2: criar_payload(2, [2, 4, 6, 8, 10, 12]),
                3: criar_payload(3, [3, 6, 9, 12, 15, 18], ganhadores=1, premio=5000),
            }
            chamadas = []

            def buscar(numero=None):
                chamadas.append(numero)
                if numero is None:
                    return payloads[3]
                return payloads[numero]

            importados = atualizar_jogos(caminho_banco, buscar)

            self.assertEqual(importados["id_sorteio"].tolist(), [2, 3])
            self.assertEqual(chamadas, [None, 2])

            with closing(sqlite3.connect(caminho_banco)) as conexao:
                self.assertEqual(
                    conexao.execute("SELECT COUNT(*) FROM sorteio").fetchone()[0],
                    3,
                )
                self.assertEqual(
                    conexao.execute(
                        "SELECT id_sorteio, sorteio_concatenado FROM sorteio "
                        "WHERE id_sorteio = 3"
                    ).fetchone(),
                    (3, "03 06 09 12 15 18"),
                )

            chamadas.clear()
            importados = atualizar_jogos(caminho_banco, buscar)
            self.assertTrue(importados.empty)
            self.assertEqual(chamadas, [None])


if __name__ == "__main__":
    unittest.main()
