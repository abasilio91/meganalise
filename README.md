# Meganalise - analisador de resultados da mega-sena

## Objetivo do projeto
- Realizar diferentes análises históricas dos números sorteados;
- Apresentar os principais resultados das análise em um dashboard simples, intuitivo e interativo;
- Propor / sugerir combinações de jogos baseados em regras pre-definidas;

## Descrição do projeto
Este projeto consiste em uma analisador de resultados históricos da mega-sena. Para isso, o projeto busca em fontes oficiais os resultados publicados no passado e salva essas informações localmente em um banco de dados. Uma série de análises é realizada baseada para identificar fatos como os descritos abaixo (lista não exaustiva):
- Frequência de sorteio de cada número;
- Intervalo temporais de ocorrências e não-ocorrências de números;
- Posição de um número em sorteios;

Cada análise é definida em especificação própria e é implementada modularmente.

## Gerador de jogos
O projeto também possui uma ferramenta para gerar jogos aleatórios com 6 a 9 dezenas e estima o valor total que o jogador deverá pagar em seus jogos. A única restrição atualmente no gerador de jogos é de *não* gerar jogos que já foram sorteados no passado.

## Implementação do projeto
O projeto é composto por diversos módulos independentes, cada um responsável por uma função específica e clara. Cada módulo possui especificação própria.

# Disclaimer
Este projeto não tem a intenção nem a pretenção de atuar como preditor de números a serem escolhidos em jogos, haja vista a natureza independente entre sorteios. No entanto, as análises deste projeto podem ser utilizadas na tomada de decisão de quais dezenas escolher em jogos, ficando a cargo do jogador decidir por tomar conclusões baseados nessas análises ou escolher números aleatoriamente.

Este projeto também não é capaz de registrar jogos, fazer pagamentos ou verificar se um jogo foi vencedor. Fica a cargo do jogador executar essas etapas diretamente pelos meios oficiais da Mega-sena.