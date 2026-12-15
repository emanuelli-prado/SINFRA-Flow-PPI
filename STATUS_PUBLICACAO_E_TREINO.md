# Conferência técnica do SINFRA Flow

**Repositório público**  [emanuelli-prado/SINFRA-Flow-PPI](https://github.com/emanuelli-prado/SINFRA-Flow-PPI)

## Notebook principal · 14/12/2026

O arquivo `notebooks/PPI_SINFRA_Flow_UNIFICADO_USP.ipynb` é a versão disponibilizada pelo link público do Colab e incluída na entrega acadêmica. Seu SHA-256 é `78628fd81f7f32c78f29f0902e50df81d3d33db497ac5f563b52d05766cfb2b9`.

Executamos localmente as 28 células de código na ordem do notebook, com a configuração padrão. A opção `EXECUTAR_VALIDACAO_REAL = False` deixou o treinamento opcional desativado. Os dois arquivos de dados, as cinco tabelas de saída e o painel HTML coincidiram byte a byte com as cópias de referência.

| Componente | Versão usada na conferência local |
| --- | --- |
| Python | 3.12.16 |
| NumPy | 2.3.5 |
| pandas | 2.2.3 |
| scikit-learn | 1.8.0 |
| Matplotlib | 3.10.8 |

## Piloto USP · 14/12/2026

Os testes locais conferem a separação por grupos e os resultados das 217 imagens do teste a partir dos CSVs. A versão portátil da planilha de partições mantém os 727 registros e remove os diretórios originais dos nomes das imagens e das anotações.

Recalculamos o erro absoluto médio e o acerto exato a partir das tabelas do piloto. O treinamento do YOLO não foi repetido nesta conferência. O notebook independente permite registrar pesos, parâmetros e previsões em uma nova execução.

Consulte o [relatório do piloto](piloto_usp/RELATORIO_RESULTADOS_REAIS_USP.md) e o [registro das verificações](STATUS_VERIFICACOES_AUTOMATICAS.json).

## Treino exploratório do YOLO11n · 15/12/2026

Conferimos os códigos SHA-256 dos [quatro arquivos recuperados](piloto_usp/resultados_reais/treinamento_exploratorio/Evidencias_YOLO_Exploratorio.md) e a integridade interna de `best.pt` e `last.pt`, sem carregar os modelos. O [registro de uma época](piloto_usp/resultados_reais/treinamento_exploratorio/results.csv) contém métricas de validação. Não há confirmação de que esses pesos tenham produzido as previsões de teste do piloto. A [verificação da origem das métricas](documentacao/PENDENCIAS_VALIDACAO.md) continua pendente.
