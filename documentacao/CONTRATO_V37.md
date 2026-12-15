# Contrato de integração proposto com SINFRA Flow V37

## Não é integração já implementada
Este contrato descreve a interface **proposta** entre o pipeline de auditoria V37 e o notebook acadêmico. Nenhum dado restrito é lido ou publicado neste pacote.

## Esquema tabular proposto
- evento_id: identificador pseudonimizado da passagem; excluído de X
- sessao_id: agrupamento por janela/câmera/campanha; usado para separar treino/teste
- n_vistas: 1 a 4
- confianca_media: número [0,1] relativo às detecções
- confianca_min: número [0,1]
- qtd_deteccoes_media: float >= 0
- iluminacao_media, nitidez_media: [0,1]
- divergencia_media: [0,1]; definição e cálculo demandam validação
- tempo_auditoria_min: custo operacional; excluído de X
- necessita_revisao: ground truth humano binário; definição e concordância pendentes

## Gate de autorização antes da integração
1. Confirmar LGPD, legitimidade do acesso, retenção, finalidade e minimização.
2. Remover caminhos absolutos, placas/identificadores e metadados sensíveis.
3. Inspecionar vazamento entre câmeras/vistas/veículos/eventos e tempo.
4. Fixar versão de código, pesos e dataset com hashes.
5. Treinar e avaliar com partição agrupada; usar teste uma vez.
6. Comparar baseline, modelo e decisão, com métricas e incertezas.
7. Liberar somente resultados agregados e autorizados em demonstrações.

## Separação conceitual
YOLO11n: detector genérico público de objetos, com demonstração funcional na V37.
Modelo tabular PPI: predição sintética da necessidade de revisão; NÃO demonstra desempenho do YOLO ou acurácia na contagem de eixos.
Otimização: ranking/seleção sob restrição de tempo; valores didáticos e sem efeito fiscalizatório.
