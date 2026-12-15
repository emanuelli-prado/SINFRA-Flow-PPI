# Limites e próximos testes

## Classificação e otimização

A demonstração usa dados sintéticos. Para uma validação externa, será necessário definir critérios de revisão humana, obter dados autorizados, preservar a independência entre grupos de treino e teste e comparar a fila com decisões observadas. O benefício estimado na simulação não mede economia financeira ou aumento real da produtividade.

## Piloto de visão computacional

1. Conferir a origem e os rótulos das imagens, incluindo as caixas de cada eixo e os grupos de vídeo inferidos dos nomes.
2. Preservar os pesos, os logs e os parâmetros da execução original para comparação.
3. Inspecionar as detecções e a conversão das anotações para investigar a supercontagem. O motivo do erro permanece em aberto.
4. Usar apenas treino e validação para decidir ajustes. Reservar um conjunto independente para a próxima avaliação.
5. Documentar as diferenças entre uma nova execução e os arquivos recebidos, incluindo MAE, acerto exato e mAP50.

## Reprodução por outra pessoa

Uma pessoa que não preparou o projeto pode seguir o [roteiro de conferência](PUBLICACAO_GITHUB.md) em um ambiente novo. Registre o commit, as versões das bibliotecas e os resultados da execução.
