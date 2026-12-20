# Constituição do projeto
Este documento trata das cláusulas-petrea do projeto. As definições e acordos descritos neste documento devem ser implementadas integralmente, sem exceções e sem alternativas. Toda e qualquer alteração no projeto deve ser validada neste documento e, caso haja divergências, o que estiver definido neste documento deve ser tomado como verdade absoluta e decisão final.

## Sobre os módulos
O projeto está dividido em módulos e cada módulo é responsável por uma função única e explicita. Nenhum módulo deve ser responsável por mais de uma função.

Cada módulo deve ser descrito e documentado em seu próprio arquivo de especificação. As especificações dos módulos ficam salvas no caminho `.specs/modulos`. Detalhes técnicos da implementação dos módulos devem estar listados na específicação de forma clara e objetiva.

O código-fonte dos módulos devem ser salvos na pasta `src` em uma subpasta com o mesmo nome do módulo. Caso haja a necessidade de se criar mais de uma subpasta, todas elas deve estar dentro da subpasta com nome do módulo.

O nome do módulo deve estar explicitamente descrito em sua especificação. Caso não esteja, rejeite a especificação e alerte o usuário. 

Não devem ser criados módulos diferentes com o mesmo nome. Nestes casos, rejeite a especificação e alerte o usuário.

## Sobre as análises
As análises feitas no projeto devem estar documentadas em especificação própria no caminho `.specs/analises`. Cada análise deve ser implementada exatamente de acordo com sua especificação, sem incluir detalhes que não foram pedidos ou remover detalhes que foram específicados. Caso haja algum problema na implementação, deve-se aguardar intervenção humana de um desenvolvedor responsável pelo projeto.

Toda análise deve gerar algum tipo de resultado visível, seja uma tabela, um gráfico ou qualquer outra forma de visualização disponível. Caso não esteja específicado o formato de retorno da análise na específicação, ela deve ser considerada incompleta. Análises incompletas não devem ser implementadas, nem mesmo parcialmente.

## Testes unitários e de integração
A cada novo módulo ou análise implementado, devem ser criados testes unitários e de integração automatizados capazes de verificar se a funcionalidade está de acordo com o esperado.

Os testes, tanto unitários quanto de integração, deve ficar salvos na pasta `testes`, dentro de uma subpasta com o nome do módulo à qual os testes se referem.

## Evolução do sistema
Cada alteração no código-fonte deve ser feita em uma branch git separadas. Ao fazer as alterações, todos os testes devem ser executados novamente. Caso haja falha nas execuções dos testes, a branch não deve ser combinada com o branch principal.

## Conceitos e definições
Ao longo de todo o projeto, nas especificações ou dentro do código-fonte, alguns termos cujo significado real possuem elevada importância negocial poderão ser mencionados. Abaixo segue uma lista *taxativa* destes termos.
 - *Fontes oficiais*: entende-se como fontes oficiais para busca de informações os websites relacionados à Caixa Econômica Federal e ao Governo Federal.