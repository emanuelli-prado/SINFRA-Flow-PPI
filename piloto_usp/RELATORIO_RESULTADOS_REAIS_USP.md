# Resultados do piloto da USP

## O que comparamos

Analisamos as previsões do YOLO11n e de uma referência que atribui a todas as imagens a mediana do treino, de três eixos. Usamos a [planilha de partições](resultados_reais/protocolo_split_PORTATIL.csv) e a [tabela de teste](resultados_reais/avaliacao_teste_real.csv) do *Truck Image Dataset* [v2.0.0](https://doi.org/10.5281/zenodo.7695824).

| Partição | Imagens | Grupos inferidos |
|---|---:|---:|
| Treino | 369 | 22 |
| Validação | 141 | 6 |
| Teste | 217 | 8 |
| Total | 727 | 36 |

Os identificadores de grupo não se repetem entre partições. Os 217 nomes de arquivo do teste coincidem com os da tabela de avaliação.

## Resultados de contagem

| Método | Erro absoluto médio em eixos por imagem | Acerto exato |
|---|---:|---:|
| Mediana do treino | 1,6313 | 23,50% |
| YOLO11n | 116,1060 | 0,00% |

O detector previu entre 12 e 326 caixas em imagens com 2 a 10 eixos anotados. Houve supercontagem em todas as imagens de teste. A referência obteve menor erro absoluto médio e maior proporção de acertos exatos.

![Contagens anotadas e previstas no teste de 217 imagens](resultados_reais/diagnostico_contagem_REAL.png)

## Alcance da avaliação

Recalculamos o erro absoluto médio e a frequência de acertos exatos. O mAP50 de 0,01214 é o valor registrado no [arquivo de comparação](resultados_reais/comparacao_baseline_yolo_REAL.csv). Recalculá-lo exigiria as detecções individuais e as caixas de referência. Não repetimos o treinamento na auditoria numérica.

Em 15/12/2026, conferimos separadamente os [arquivos do treino exploratório](resultados_reais/treinamento_exploratorio/Evidencias_YOLO_Exploratorio.md). O mAP50 de 0,0001 corresponde à validação de uma época. Ainda não identificamos quais pesos geraram as previsões de teste usadas na tabela acima.

A [fila exploratória](resultados_reais/ranking_revisao_REAL.csv) selecionou 18 imagens sob limite hipotético de 90 minutos. A falha de contagem impede recomendar essa fila para uso em campo. Precisamos examinar as anotações, sua conversão e as detecções para identificar a origem do erro. O estudo não avalia a condição de eixo suspenso.
