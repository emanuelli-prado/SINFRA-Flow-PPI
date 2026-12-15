# Conferência técnica | 14 de dezembro de 2026

**Destino da versão pública**  [emanuelli-prado/SINFRA-Flow-PPI](https://github.com/emanuelli-prado/SINFRA-Flow-PPI)

## Notebook principal

O arquivo `notebooks/PPI_SINFRA_Flow_UNIFICADO_USP.ipynb` coincide com a versão final de mesmo conteúdo na pasta Colab Notebooks do grupo e com a cópia da entrega acadêmica. Seu SHA-256 é `bf9b3787c505be43330e75f9c9658e0ba83c17efe28d24c86de42cd3f3c84bea`.

Em execução local com a configuração padrão, as 28 células de código foram percorridas em ordem. A opção `EXECUTAR_VALIDACAO_REAL = False` deixou o treinamento opcional desativado. Os dois arquivos de dados, as cinco tabelas de saída e o painel HTML coincidiram byte a byte com as cópias de referência.

| Componente | Versão usada na conferência local |
| --- | --- |
| Python | 3.12.16 |
| NumPy | 2.3.5 |
| pandas | 2.2.3 |
| scikit-learn | 1.8.0 |
| Matplotlib | 3.10.8 |

## Piloto USP

Os testes locais conferem a separação por grupos e os resultados das 217 imagens do teste a partir dos CSVs. A versão portátil da planilha de partições mantém os 727 registros e remove os diretórios originais dos nomes das imagens e das anotações.

O grupo forneceu as métricas do detector. Para reproduzir o treino, é preciso executar o notebook independente, registrar as versões do ambiente e comparar os pesos, os logs e as previsões com o experimento de origem. A conferência local não treinou o YOLO.

Consulte o [relatório do piloto](piloto_usp/RELATORIO_RESULTADOS_REAIS_USP.md) e o [registro das verificações](STATUS_VERIFICACOES_AUTOMATICAS.json).
