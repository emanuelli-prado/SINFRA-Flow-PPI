# Piloto USP — avaliação documental das saídas reais recebidas (14/12/2026)

**Status:** arquivos de resultados fornecidos pela equipe. O arquivo `status_execucao_real.json` declara `treinamento_yolo_realizado=true`; neste trabalho de auditoria **não foi executado novamente** o treinamento nem verificado o checkpoint/arquivo de pesos ou as imagens e labels originais.

## Proveniência

Truck Image Dataset v2.0.0 (Marcomini e Cunha, Universidade de São Paulo), DOI: https://doi.org/10.5281/zenodo.7695824. O repositório Zenodo confirma 727 imagens e anotação LabelMe com classes Truck, Axle, Tandem e Tridem. Licença CC BY 4.0. O arquivo `proveniencia.json` registra o checksum informado na origem. A auditoria numérica usou as planilhas e não recalculou o hash do ZIP bruto de 640,6 MB.

## Validações possíveis com os arquivos recebidos

- **727 imagens** únicas, **36 grupos** inferidos de vídeo; 369 treino (22 grupos), 141 validação (6 grupos), 217 teste (8 grupos).
- Nenhum identificador de grupo se repete entre treino, validação e teste na planilha. Isso não substitui inspeção sobre independência real das capturas.
- Os **217 arquivos** de `avaliacao_teste_real.csv` coincidem com o split teste e o erro absoluto individual foi corretamente calculado.
- Mediana do alvo no treino = **3 eixos**. Baseline MAE **1,6313** e acerto exato **23,50%**, recalculados sobre o teste.
- YOLO11n MAE **116,1060** e acerto exato **0%**, recalculados sobre o teste; mAP50 **0,01214** informado no CSV de comparação (não recalculável sem as detecções/labels originais).
- Eixos anotados variam de **2 a 10** e caixas previstas de **12 a 326** no teste, indicando erro grave de supercontagem.
- A fila heurística lista 217 imagens, com **18** selecionadas, total hipotético **90 minutos** (5 min/imagem). A fila não deve ser descrita como ranking operacional validado; seu detector de origem é pouco confiável.

## Conclusão científica

O piloto usa uma base de imagens reais e **apresenta um resultado negativo** no experimento enviado: o YOLO tem desempenho muito inferior ao baseline em contagem de eixos. Este resultado pode ser apresentado com transparência, pois evidencia uma limitação do estágio atual. Não se deve afirmar que a contagem de eixos ou o mAP foram bem-sucedidos, nem que o modelo detecta eixo suspenso, que não é um rótulo avaliado.

As possíveis causas (múltiplas falsas detecções, problemas de anotação ou conversão, tamanho de imagem, limiar de confiança, falta de treino) **não foram diagnosticadas**; são hipóteses que só podem ser examinadas com imagens, labels, pesos e logs.

## O que ainda falta para auditar a execução de ponta a ponta

1. Checkpoint YOLO treinado e logs do treino (versões, épocas, parâmetros e semente).
2. Imagens/labels originais públicas ou download validado por checksum, com inspeção visual de anotações.
3. Inferência repetida no teste reservado, mantendo o mesmo split e as mesmas métricas.
4. Investigação do excesso de detecções e, caso haja ajustes, novo protocolo sem usar o teste para escolher hiperparâmetros.

