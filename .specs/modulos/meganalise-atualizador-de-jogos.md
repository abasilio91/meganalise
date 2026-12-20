# Módulo atualizador de jogos

## Descrição
Este módulo é responsável por buscar na internet, em fontes oficiais, os resultados passados dos jogos e salvá-los em um banco de dados local. 

Caso o jogo já tenha sido registrado no banco de dados, não deve ser feito um novo registro, de forma que cada jogo passado seja um registro único no banco de dados.

## Implementação
Crie um webcrawler usando linguagem Python. A busca no Google foi verificada durante a implementação, mas os resultados não foram utilizáveis; por isso, o módulo consulta diretamente a API oficial da CAIXA em `https://servicebus2.caixa.gov.br/portaldeloterias/api/megasena`, que fornece o resultado mais recente e os resultados históricos por número de concurso.

O crawler deve buscar as seguintes informações:
- Número do sorteio;
- Data do sorteio;
- Dezenas sorteadas;
- Indicador se houve ganhadores ou não;
- Valor do prêmio daquele jogo;

Em seguida, o crawler deve criar um DataFrame pandas que agrupe as informações coletadas. Cada dezena sorteada deve estar discreta em sua própria coluna (`numero1` a `numero6`), em ordem crescente.

Além disso, o crawler também deve criar uma coluna `sorteio_concatenado`, que concatena as dezenas sorteadas em uma string, separados por espaços. Por exemplo, se as dezenas sorteadas em um jogo qualquer foram 01, 03, 05, 07, 09, 11, a coluna `sorteio_concatenado` será `"01 03 05 07 09 11"`.

O indicador de ganhador e o valor do prêmio correspondem à faixa principal (6 acertos) da CAIXA. O indicador usa `S` quando a faixa teve um ou mais ganhadores e `N` caso contrário; o valor é o prêmio por ganhador informado pela CAIXA.

O número do concurso é salvo em `id_sorteio`, que é a chave primária da tabela. O módulo importa todos os concursos ainda ausentes e não altera registros já existentes.

Por fim, o crawler deve salvar essas informações na tabela `sorteio` do banco de dados `database/meganalise.db`. O nome `soreio` na especificação original era um erro de digitação; o esquema existente define a tabela como `sorteio`.

### Execução

Instale as dependências com `python -m pip install -r requirements.txt`. No PowerShell, execute:

```powershell
$env:PYTHONPATH = "src"
python -m megaAtualizaJogos
```

Testes unitários e de integração:

```powershell
$env:PYTHONPATH = "src"
python -m unittest discover -s testes\megaAtualizaJogos -v
```

## Nome do módulo
megaAtualizaJogos