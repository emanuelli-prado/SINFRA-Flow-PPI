# Evidências recuperadas — execução exploratória YOLO11n

Conferência dos quatro arquivos recebidos em 15/12/2026.

- `args.yaml`: YOLO11n, tarefa detect, 1 época, imgsz 320, CPU, batch 8, seed 42, split de validação.
- `results.csv`: uma linha de época; tempo registrado 86,9246 s; precisão 0,00581; recall 0,00375; mAP50 0,0001; mAP50–95 0,00001. São métricas de validação do treino, não MAE de contagem em teste.
- `best.pt` e `last.pt`: contêineres ZIP PyTorch, CRC de todas as entradas sem erro. Não foram desserializados nem executados. A integridade estrutural não comprova desempenho ou associação com uma avaliação específica.

O MAE de 35,4470 foi informado pela integrante, mas não consta nos quatro arquivos recebidos. O MAE de 116,1060 e o mAP50 de 0,01214 publicados permanecem associados à avaliação previamente documentada. Não foi comprovada a correspondência dos pesos recuperados com essa avaliação. O protocolo de reprodução independente prevê 10 épocas e 640 px, preferencialmente GPU. A reprodução integral permanece pendente.

## SHA-256 dos arquivos originais

- `args.yaml`: `5a361ee53d2cf3c0fb19ddbd52e2861f8d2ddc5977d1dbfdcfb4c0628f928481`
- `results.csv`: `21740ecda72b3f132ebe35edb255272e25387ffbff4294d52fae7027bd6977c5`
- `best.pt`: `2c2902e0727263c5495d777c4ffdfc8aa1a095f4b900d6a3480ed3dff75e8d37`
- `last.pt`: `7e6ba48e8dda85a74749df7c11b4e76484b367dd5783254652b61d104e4d95d3`
