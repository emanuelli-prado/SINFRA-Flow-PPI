# Contagem de eixos em fotografias de caminhões

## Fonte e unidade de análise

Utilizamos como referência o [Truck Image Dataset, versão 2.0.0](https://doi.org/10.5281/zenodo.7695824), de Leandro Arab Marcomini e André Luiz Cunha, USP, sob licença CC BY 4.0. O conjunto reúne 727 fotografias laterais com anotações LabelMe. Cada observação corresponde a uma fotografia. O alvo é a soma dos objetos da classe `Axle` na imagem. As classes `Tandem` e `Tridem` não são adicionadas a essa contagem.

O [registro de origem](resultados_reais/proveniencia.json) contém o DOI, a versão, o tamanho e os identificadores de integridade do arquivo. O conjunto original ocupa aproximadamente 641 MB.

## Procedimento do piloto

1. Associamos os nomes das imagens às anotações e identificamos o grupo de vídeo a partir do nome do arquivo.
2. Separamos os grupos em treino, validação e teste. A planilha registra 369, 141 e 217 imagens, respectivamente.
3. Definimos a previsão de referência pela mediana do treino, equivalente a três eixos por imagem.
4. Comparamos as contagens do YOLO11n com as anotações das mesmas 217 imagens de teste. Usamos o erro absoluto médio e a proporção de acertos exatos.
5. Examinamos separadamente uma fila exploratória baseada em sinais de incerteza do detector, limitada a 90 minutos. Cada imagem recebeu um custo hipotético de cinco minutos.

## Reprodução

Para conferir os números das planilhas, execute `python scripts/auditar_resultados_usp.py` na raiz do projeto. Para refazer o treino, use o [notebook independente](../notebooks/SINFRA_Flow_Treinamento_USP_Independente_Colab.ipynb). Esse procedimento baixa a base, converte as caixas para o formato YOLO e prevê dez épocas de ajuste. A execução de conferência da entrega limitou-se à auditoria numérica.

O [relatório de resultados](RELATORIO_RESULTADOS_REAIS_USP.md) descreve os erros e as limitações. Uma contagem de eixos visíveis não permite determinar quais estão suspensos.
