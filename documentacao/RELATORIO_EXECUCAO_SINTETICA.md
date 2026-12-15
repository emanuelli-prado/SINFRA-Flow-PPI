# Relatório de execução — SINFRA Flow PPI (SINTÉTICO)

Notebook completo executado sem erro no ambiente de construção.

- 960 vistas de câmera geradas artificialmente, consolidadas em 240 eventos e 20 sessões.
- Treino: 192 eventos; teste: 48 eventos; sessões entre treino/teste sem sobreposição.
- Modelo selecionado pelo protocolo ilustrativo de CV agrupada: Random Forest.
- Average Precision no teste: baseline 0.417; Random Forest 0.684.
- Recall no teste: baseline 0.000; Random Forest 0.500.
- CSVs e dashboard HTML offline gerados por notebook.

**Atenção:** números resultantes de rótulos e características sintéticos, não possuem validade para o desempenho real do SINFRA Flow, auditoria rodoviária ou contagem de eixos.

**Limitação metodológica:** um conjunto sintético cuja regra geradora é acessível ao experimentador serve apenas para demonstrar metodologia, não substitui validação externa. A seleção de modelos e posterior OOF para a decisão são uma simplificação didática; futuros resultados reais exigem aninhamento/validação adicional conforme protocolo científico.
