# Delimitação do estudo

## Por que é compreensível o uso de dados sintéticos no nosso caso?

Para estudar a fila de auditoria, precisávamos associar cada passagem a um parecer humano e a um tempo de análise. A base pública da USP contém fotografias e marcações de eixos, sem esses dois campos. Simulamos as passagens para comparar os métodos de seleção sob as mesmas condições. Mantivemos o piloto de visão computacional separado para respeitar a finalidade de cada base.

| Pergunta | Dados | Limite da conclusão |
|---|---|---|
| Quais passagens selecionar em 180 minutos? | 240 eventos simulados | Benefício estimado sob custos hipotéticos |
| Quantos eixos estão anotados por imagem? | 727 fotografias da USP, com 217 no teste | Erro de contagem no teste, sem identificação de eixo suspenso |
| Como incorporar a análise ao demonstrador V37? | Proposta de integração | A validação em campo exigiria uma nova avaliação |
