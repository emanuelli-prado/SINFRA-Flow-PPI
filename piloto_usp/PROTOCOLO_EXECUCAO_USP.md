# Piloto USP — apêndice técnico (estado: resultados recebidos, detector com desempenho inadequado)

## Origem e escopo
**Fonte verificada:** https://zenodo.org/records/7695824, *Truck Image Dataset*, v2.0.0, autores Leandro Arab Marcomini e André Luiz Cunha (USP). 727 imagens anotadas de caminhões, tomadas de três câmeras em cinco locais de São Paulo, com objetos Truck, Axle, Tandem e Tridem, em JPG e JSON LabelMe. Licença: CC BY 4.0. Download original: `Truck.zip`, aproximadamente 640,6 MB. O uso requer atribuição da fonte.

O piloto aborda contagem das anotações de `Axle`. **Não há rótulo da condição de eixo suspenso.** Não é tecnicamente válido alegar que contar eixos visíveis prova suspensão, contato com pista, infração ou pesagem.

## Método presente no notebook
1. Baixar `Truck.zip` pela API Zenodo e registrar origem, versão, URL, tamanho e checksum.
2. Extrair apenas imagens e anotações, verificar correspondência e qualidade dos pares.
3. Converter a classe `Axle` de LabelMe para formato YOLO, após inspecionar visualmente anotação e taxonomia.
4. Agrupar fotografias por vídeo/captura inferido dos nomes dos arquivos; segregar treino, validação e teste por grupo, verificando que não há compartilhamento de origens.
5. Criar baseline de contagem usando mediana dos alvos no treino.
6. Treinar YOLO11n para caixas `Axle` com 10 épocas, utilizando apenas treino/validação.
7. Avaliar no teste reservado: MAE de contagem, acerto exato e mAP50; examinar matriz de erros e exemplos visuais.
8. Gerar a fila heurística por incerteza observável, sem usar gabarito do conjunto de teste para decidir prioridades.

## Estado da evidência — 14/12/2026
- Código de treino/avaliação localizado no notebook unificado.
- Foram recebidos seis arquivos de resultados do grupo com status declarando treino realizado. O teste informado contém 217 fotografias reais, e os CSVs conferem numericamente.
- A avaliação informa MAE 116,1060 e acerto exato 0% para YOLO11n; o baseline por mediana tem MAE 1,6313. mAP50 reportado: 0,01214. Resultado **negativo**, com supercontagem.
- Não foram disponibilizados pesos de treino/logs/arquivos de imagens para reprodução independente do YOLO.
- A auditoria documental pode ser executada com `python scripts/auditar_resultados_usp.py` sem download.
- Nenhuma avaliação de eixo suspenso efetuada.

## Relato correto na banca
“O experimento principal demonstra um pipeline de classificação e otimização com dados sintéticos. Como apêndice, disponibilizamos um protocolo de detecção e contagem de eixos em fotografias reais e anotadas da USP, cuja avaliação quantitativa enviada pelo grupo mostrou resultado insatisfatório: YOLO MAE 116,1060 versus baseline 1,6313 e mAP50 0,01214. Os cálculos do CSV foram conferidos, mas o treinamento ainda não foi reproduzido independentemente. Não confundimos AP da classificação sintética com mAP da detecção real.”
