# Como conferir a versão do GitHub

## Obter o projeto

Baixe **Code → Download ZIP** e extraia o conteúdo, ou execute os dois comandos abaixo.

```bash
git clone https://github.com/emanuelli-prado/SINFRA-Flow-PPI.git
cd SINFRA-Flow-PPI
```

## Testar a partir da raiz

1. Em um ambiente virtual, execute `python -m pip install -r requirements.txt`.
2. Execute `python scripts/verificar_entrega.py`. O resultado esperado é `VERIFICACAO_MINIMA_APROVADA=10_ITENS`.
3. Execute `python scripts/auditar_resultados_usp.py`. Confira os 217 registros de teste e os erros médios de 1,6313 para a mediana e 116,1060 para o YOLO11n.
4. Abra o [notebook unificado](../notebooks/PPI_SINFRA_Flow_UNIFICADO_USP.ipynb). Execute todas as células com a configuração padrão e verifique a geração do ZIP. Se usar Jupyter local, procure a pasta `sinfrappicolab_saida` no diretório de execução.
5. Abra o painel HTML do ZIP. Em 180 minutos, a versão conferida mostra 31 eventos e 187,32 pontos. Consulte os [cenários de referência](../saida/cenarios_orcamento_SINTETICO.csv) para os outros orçamentos.

## Registrar uma reprodução independente

Anote o identificador do commit, a versão do Python e das bibliotecas, os comandos executados e eventuais divergências. Para investigar diferenças numéricas, use as [versões da conferência local](../STATUS_PUBLICACAO_E_TREINO.md).

## Manter o repositório público

Publique somente dados autorizados. Mantenha fora do histórico os arquivos de credenciais, imagens institucionais, pesos, diretórios de treinamento e o ZIP bruto da USP. Use o protocolo de partições portátil para a auditoria.
