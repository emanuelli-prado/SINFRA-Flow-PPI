#!/usr/bin/env python3
"""Recalcula as métricas em CSV do piloto USP. Não reproduz o treino YOLO."""
from pathlib import Path
import json
import pandas as pd
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
P=ROOT/'piloto_usp'/'resultados_reais'
split=pd.read_csv(P/'protocolo_split_PORTATIL.csv');eval=pd.read_csv(P/'avaliacao_teste_real.csv');rank=pd.read_csv(P/'ranking_revisao_REAL.csv');comp=pd.read_csv(P/'comparacao_baseline_yolo_REAL.csv')
assert len(split)==727 and split.arquivo.is_unique
assert len(eval)==217 and eval.arquivo.is_unique
assert set(eval.arquivo)==set(split.loc[split.split=='test','arquivo'])
for a,b in [('train','val'),('train','test'),('val','test')]:
    assert set(split.loc[split.split==a,'grupo_video']).isdisjoint(set(split.loc[split.split==b,'grupo_video']))
assert np.array_equal(eval.erro_absoluto,(eval.n_axle-eval.n_axle_predito).abs())
med=split.loc[split.split=='train','n_axle'].median()
mae_baseline=(eval.n_axle-med).abs().mean();mae_yolo=eval.erro_absoluto.mean();exato_yolo=(eval.erro_absoluto==0).mean()
assert np.isclose(mae_baseline,comp.iloc[0].MAE_contagem_teste)
assert np.isclose(mae_yolo,comp.iloc[1].MAE_contagem_teste)
assert np.isclose(exato_yolo,comp.iloc[1].acerto_exato_teste)
assert set(rank.arquivo)==set(eval.arquivo)
print(f'Imagens={len(split)}, treino={sum(split.split=="train")}, validação={sum(split.split=="val")}, teste={len(eval)}')
print(f'MAE baseline={mae_baseline:.4f}; MAE YOLO={mae_yolo:.4f}; acerto exato YOLO={exato_yolo:.2%}')
print(f'mAP50 (reportado, não independente)={comp.iloc[1].mAP50:.5f}')
print(f'Predições min/max={eval.n_axle_predito.min()}/{eval.n_axle_predito.max()}; verdade min/max={eval.n_axle.min()}/{eval.n_axle.max()}')
print('ATENÇÃO: treinamento YOLO NÃO reproduzido nesta auditoria; detector pior que o baseline.')
