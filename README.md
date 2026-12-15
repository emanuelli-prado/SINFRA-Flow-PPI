# SINFRA Flow | PPI GovTech

**IFMT · Campus Várzea Grande · Aprendizagem Computacional**

**Autoras**  
Emanuelli Prado Sales, Jenniffer Karla Da Silva Araujo, Juliana Silva de Jesus e Thayanne Melgueiro da Silva Bezerra Pinheiro

**Orientação**  
Robson Keemps da Silva

[**Abrir o notebook principal no Google Colab**](https://colab.research.google.com/github/emanuelli-prado/SINFRA-Flow-PPI/blob/main/notebooks/PPI_SINFRA_Flow_UNIFICADO_USP.ipynb) · [Ver o notebook no GitHub](notebooks/PPI_SINFRA_Flow_UNIFICADO_USP.ipynb) · [Consultar a auditoria do piloto USP](piloto_usp/RELATORIO_RESULTADOS_REAIS_USP.md)

## Quais eventos revisar em 180 minutos?

Simulamos uma fila de revisão humana para selecionar as passagens que um auditor consegue analisar em três horas. Cada evento reúne quatro vistas de câmera. Estimamos a probabilidade de revisão e usamos o algoritmo da mochila 0/1 para escolher o conjunto de maior benefício estimado.

Na simulação, **31 dos 240 eventos** ocuparam os 180 minutos disponíveis. A escolha maximizou a soma das probabilidades de revisão multiplicadas por dez. Os rótulos, os tempos e os benefícios são artificiais.

| Estratégia | Eventos | Minutos usados | Benefício simulado |
| --- | ---: | ---: | ---: |
| Mochila 0/1 | 31 | 180 | 187,3151 |
| Maior benefício por minuto | 31 | 178 | 185,7552 |
| Maior benefício absoluto | 19 | 180 | 140,6167 |

A solução da mochila superou a regra de maior benefício por minuto em **0,84%** e a de maior benefício absoluto em **33,21%**. [Comparação das estratégias](saida/comparacao_estrategias_SINTETICO.csv) · [Cenários de 90, 180 e 300 minutos](saida/cenarios_orcamento_SINTETICO.csv)

## Executar a demonstração

1. Abra o [notebook unificado](notebooks/PPI_SINFRA_Flow_UNIFICADO_USP.ipynb) no Colab pelo link acima ou envie o arquivo pelo menu **Arquivo → Fazer upload de notebook**.
2. Mantenha `EXECUTAR_VALIDACAO_REAL = False` e selecione **Ambiente de execução → Executar tudo**. A Parte A gera os próprios dados e dispensa imagens e GPU.
3. Confira as tabelas de teste e decisão. Extraia o ZIP gerado e abra `saida/dashboard_sinfra_flow_SINTETICO.html` no navegador. Mova o controle de tempo para observar como a fila muda.

Para ver a demonstração sem executar Python, baixe o [painel HTML](saida/dashboard_sinfra_flow_SINTETICO.html) e abra a cópia localmente.

## Parte A · Classificação com dados sintéticos

O [ETL](etl/etl_sinfra_flow.py) gera 960 vistas e as consolida em 240 eventos de 20 sessões com semente 42. A variável-alvo é `necessita_revisao`. O modelo usa número de vistas, confiança média e mínima, média de detecções, iluminação, nitidez e divergência entre vistas. Identificadores, custo em minutos e rótulo ficam fora das entradas.

Separamos 192 eventos para o treino e 48 para o teste, sem sessões em comum. A validação cruzada em quatro partições por sessão compara o modelo de referência, a regressão logística e o Random Forest pela precisão média (AP). A fila usa probabilidades calculadas fora da partição de treino de cada evento.

| Modelo no teste sintético | AP | Revocação | Precisão | F1 |
| --- | ---: | ---: | ---: | ---: |
| Referência pela proporção da classe | 0,4167 | 0,0000 | 0,0000 | 0,0000 |
| Random Forest | 0,6838 | 0,5000 | 0,7143 | 0,5882 |

[Resultados de teste](saida/comparacao_baseline_modelo_SINTETICO.csv) · [Previsões por evento](saida/previsoes_SINTETICAS.csv) · [Eventos selecionados](saida/ranking_decisao_SINTETICO.csv) · [Limitações da simulação](documentacao/RELATORIO_EXECUCAO_SINTETICA.md)

## Parte B · Contagem de eixos em imagens da USP

No piloto complementar, investigamos a contagem de eixos visíveis por fotografia. A base do *Truck Image Dataset* contém 727 imagens. A divisão adotada reúne 369 para treino, 141 para validação e 217 para teste. Os 36 grupos inferidos pelos nomes dos vídeos aparecem em uma única partição cada.

| Método | Erro absoluto médio em eixos por imagem | Acerto exato |
| --- | ---: | ---: |
| Mediana do treino (3 eixos) | 1,6313 | 23,50% |
| YOLO11n | 116,1060 | 0,00% |

**O detector superestimou as contagens nas 217 imagens de teste.** As anotações variam de 2 a 10 eixos e as previsões variam de 12 a 326. Recalculamos o erro médio e o acerto exato a partir das previsões por imagem. O mAP50 de 0,01214 consta na [tabela do piloto](piloto_usp/resultados_reais/comparacao_baseline_yolo_REAL.csv). Não repetimos o treino nem recalculamos o mAP50.

![Contagens de referência e previsões do detector no teste da USP](piloto_usp/resultados_reais/diagnostico_contagem_REAL.png)

[Avaliação por imagem](piloto_usp/resultados_reais/avaliacao_teste_real.csv) · [Protocolo do piloto](piloto_usp/PROTOCOLO_EXECUCAO_USP.md) · [Relatório do piloto](piloto_usp/RELATORIO_RESULTADOS_REAIS_USP.md)

### O que mostram os arquivos recuperados?

Em 15/12/2026, conferimos os [arquivos de um treino exploratório](piloto_usp/resultados_reais/treinamento_exploratorio/Evidencias_YOLO_Exploratorio.md) do YOLO11n. A [configuração](piloto_usp/resultados_reais/treinamento_exploratorio/args.yaml) registra **1 época, imagens de 320 px e uso de CPU**. O [registro de validação](piloto_usp/resultados_reais/treinamento_exploratorio/results.csv) informa mAP50 de 0,0001. Esse arquivo não traz o erro de contagem nas 217 imagens de teste.

**Ainda não confirmamos se os pesos `best.pt` e `last.pt` geraram as previsões do piloto.** Mantivemos os resultados da tabela acima. A [reprodução independente](documentacao/PENDENCIAS_VALIDACAO.md) continua pendente.

O [notebook de treino independente](notebooks/SINFRA_Flow_Treinamento_USP_Independente_Colab.ipynb) é opcional. Ele baixa cerca de 641 MB do Zenodo e prevê uma nova execução de 10 épocas com imagens de 640 px, de preferência em GPU. O notebook exporta os pesos, as configurações e as métricas para comparar execuções.

## Reprodução local

Com Python em um ambiente virtual, execute na raiz do projeto.

```bash
python -m pip install -r requirements.txt
python scripts/verificar_entrega.py
python scripts/auditar_resultados_usp.py
python -m notebook
```

O primeiro script confere os arquivos, a geração da base e os resultados. O segundo recalcula as métricas do piloto pelos CSVs. Para uma análise interativa, abra o [notebook de auditoria](notebooks/03_AUDITORIA_PILOTO_USP_RESULTADOS.ipynb) após extrair ou clonar o projeto completo. A [planilha de partições](piloto_usp/resultados_reais/protocolo_split_PORTATIL.csv) preserva os dados do protocolo de divisão e usa os nomes dos arquivos sem caminhos locais.

[Como reproduzir e conferir a entrega](documentacao/PUBLICACAO_GITHUB.md) · [Versões e verificações](STATUS_PUBLICACAO_E_TREINO.md) · [Limitações e próximos testes](documentacao/PENDENCIAS_VALIDACAO.md)

## Escopo e referências

O SINFRA Flow V37 é um demonstrador separado. O [contrato de integração](documentacao/CONTRATO_V37.md) descreve uma proposta. Nenhum dos experimentos valida a identificação de eixos suspensos, a pesagem, a autuação ou o uso em fiscalização. A cópia pública contém as tabelas de resultados e os dados sintéticos. Imagens institucionais e a base bruta da USP ficam fora do repositório.

- [PPI GovTech do IFMT](https://github.com/Schavess/ifmt-vg-ac/blob/main/ppi/README.md) e [modelo Comparece MT](https://github.com/Schavess/ifmt-vg-ac/tree/main/ppi_molde_comparece_mt).
- Marcomini, L. A. e Cunha, A. L. [*Truck Image Dataset*, v2.0.0](https://doi.org/10.5281/zenodo.7695824). USP, Zenodo. [Licença CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Registro de origem do arquivo](piloto_usp/resultados_reais/proveniencia.json).
- Marcomini, L. A. e Cunha, A. L. (2022). [*Truck Axle Detection with Convolutional Neural Networks*](https://arxiv.org/abs/2204.01868).
