# Limites e próximos testes

## Classificação e seleção de passagens

A primeira etapa de uma validação externa seria definir os critérios de revisão humana e obter dados autorizados. Com tempos observados e decisões de auditores, poderíamos comparar o benefício estimado com o número de casos efetivamente confirmados. Os pontos da simulação não medem economia financeira nem produtividade institucional.

## Piloto de contagem

O detector superestimou todas as contagens do teste. Para investigar a origem da diferença, propomos examinar as caixas de referência, a conversão das coordenadas e as detecções nas imagens de treino e validação. Uma nova avaliação precisa de um teste independente dos ajustes realizados.

### Como verificar a origem das métricas

1. **Identificar os pesos usados no teste.** Os [arquivos recuperados](../piloto_usp/resultados_reais/treinamento_exploratorio/Evidencias_YOLO_Exploratorio.md) documentam uma época em CPU, com imagens de 320 px. Precisamos de um registro que associe o SHA-256 do arquivo de pesos à configuração de inferência e às previsões das 217 imagens.
2. **Conferir a contagem por imagem.** Com os pesos e parâmetros identificados, comparar as novas contagens com a [tabela do piloto](../piloto_usp/resultados_reais/avaliacao_teste_real.csv) e recalcular o erro absoluto médio e o acerto exato. Para conferir o mAP50, também precisamos das caixas previstas, das respectivas confianças e das anotações de referência.
3. **Registrar uma nova execução separadamente.** O [notebook independente](../notebooks/SINFRA_Flow_Treinamento_USP_Independente_Colab.ipynb) prevê 10 épocas e 640 px. Guardar os parâmetros, os pesos e as previsões dessa execução para permitir uma comparação com o piloto.

A [proveniência da base](../piloto_usp/resultados_reais/proveniencia.json) inclui a versão, o DOI e os identificadores de integridade. Não temos registro da data do download original.

## Reprodução

Conferimos localmente os resultados da simulação e os cálculos dos CSVs. O [roteiro de reprodução](PUBLICACAO_GITHUB.md) permite que outra equipe repita as etapas e registre diferenças de ambiente. Ainda não temos registro de um teste por outro grupo.
