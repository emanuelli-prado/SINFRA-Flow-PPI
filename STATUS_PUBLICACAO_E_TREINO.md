# Conferência técnica | 14 de dezembro de 2026

**Repositório público**  [emanuelli-prado/SINFRA-Flow-PPI](https://github.com/emanuelli-prado/SINFRA-Flow-PPI)

## Notebook principal

O arquivo `notebooks/PPI_SINFRA_Flow_UNIFICADO_USP.ipynb` é a versão disponibilizada pelo link público do Colab e incluída na entrega acadêmica. Seu SHA-256 é `78628fd81f7f32c78f29f0902e50df81d3d33db497ac5f563b52d05766cfb2b9`.

Executamos localmente as 28 células de código na ordem do notebook, com a configuração padrão. A opção `EXECUTAR_VALIDACAO_REAL = False` deixou o treinamento opcional desativado. Os dois arquivos de dados, as cinco tabelas de saída e o painel HTML coincidiram byte a byte com as cópias de referência.

| Componente | Versão usada na conferência local |
| --- | --- |
| Python | 3.12.16 |
| NumPy | 2.3.5 |
| pandas | 2.2.3 |
| scikit-learn | 1.8.0 |
| Matplotlib | 3.10.8 |

## Piloto USP

Os testes locais conferem a separação por grupos e os resultados das 217 imagens do teste a partir dos CSVs. A versão portátil da planilha de partições mantém os 727 registros e remove os diretórios originais dos nomes das imagens e das anotações.

Recalculamos o erro absoluto médio e o acerto exato a partir das tabelas do piloto. O treinamento do YOLO não foi repetido nesta conferência. O notebook independente permite registrar pesos, parâmetros e previsões em uma nova execução.

Consulte o [relatório do piloto](piloto_usp/RELATORIO_RESULTADOS_REAIS_USP.md) e o [registro das verificações](STATUS_VERIFICACOES_AUTOMATICAS.json).
