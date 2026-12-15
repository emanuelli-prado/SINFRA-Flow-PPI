"""ETL acadêmico demonstrativo para a PPI SINFRA Flow.
Gera SOMENTE dados sintéticos por sessão/evento/visada, sem imagens ou caminhos privados.
Para uma base verdadeira, execute pipeline validado e documente proveniência em separado.
"""
from pathlib import Path
import argparse
import numpy as np
import pandas as pd

SCHEMA=['sessao_id','evento_id','vista_id','camera','confianca_veiculo',
        'qtd_deteccoes','iluminacao','nitidez','divergencia_rodas',
        'tempo_auditoria_min','necessita_revisao']

def criar_base_sintetica(n_eventos=240, seed=42):
    rng=np.random.default_rng(seed)
    linhas=[]
    for e in range(n_eventos):
        sessao=e//12
        evento=f'EVT_{e:04d}'
        # Variáveis geradas antes do rótulo e características correlacionadas por evento.
        iluminacao=float(np.clip(rng.beta(5,2),.05,.99))
        nitidez=float(np.clip(rng.beta(5,2),.05,.99))
        divergencia=float(np.clip(rng.beta(2,5),.01,.99))
        prob=1/(1+np.exp(-(-2.0+3.3*divergencia+1.3*(1-nitidez)+1.2*(1-iluminacao))))
        y=int(rng.random()<prob)
        custo=int(rng.integers(5,17))
        for v in range(4):
            conf=float(np.clip(.7+.22*iluminacao+.08*nitidez+rng.normal(0,.09),.02,.99))
            det=int(rng.integers(1,5))
            linhas.append((sessao,evento,f'{evento}_V{v+1}',f'CAM_{v+1}',conf,
                det, float(np.clip(iluminacao+rng.normal(0,.08),0,1)),
                float(np.clip(nitidez+rng.normal(0,.08),0,1)),
                float(np.clip(divergencia+rng.normal(0,.09),0,1)),custo,y))
    return pd.DataFrame(linhas,columns=SCHEMA)

def consolidar_eventos(vistas):
    # Jamais usar ID, rótulo, resultado posterior ou decisão humana como feature.
    grp=vistas.groupby('evento_id',sort=True)
    saida=grp.agg(sessao_id=('sessao_id','first'),
                  n_vistas=('vista_id','nunique'),
                  confianca_media=('confianca_veiculo','mean'),
                  confianca_min=('confianca_veiculo','min'),
                  qtd_deteccoes_media=('qtd_deteccoes','mean'),
                  iluminacao_media=('iluminacao','mean'),
                  nitidez_media=('nitidez','mean'),
                  divergencia_media=('divergencia_rodas','mean'),
                  tempo_auditoria_min=('tempo_auditoria_min','first'),
                  necessita_revisao=('necessita_revisao','first')).reset_index()
    assert grp['necessita_revisao'].nunique().max()==1, 'Rótulos divergentes entre vistas.'
    assert grp['sessao_id'].nunique().max()==1, 'Sessões inconsistentes.'
    assert grp['tempo_auditoria_min'].nunique().max()==1, 'Custos inconsistentes.'
    assert saida.evento_id.is_unique
    assert saida.n_vistas.between(1,4).all()
    assert saida.necessita_revisao.isin([0,1]).all()
    return saida

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--saida',default='dados')
    p.add_argument('--eventos',type=int,default=240)
    p.add_argument('--seed',type=int,default=42)
    args=p.parse_args()
    destino=Path(args.saida); destino.mkdir(parents=True,exist_ok=True)
    vistas=criar_base_sintetica(args.eventos,args.seed)
    eventos=consolidar_eventos(vistas)
    vistas.to_csv(destino/'vistas_sinteticas.csv',index=False,encoding='utf-8-sig')
    eventos.to_csv(destino/'base_analitica_sintetica.csv',index=False,encoding='utf-8-sig')
    print(f'ETL_SINTETICO_OK=True EVENTOS={len(eventos)} VISTAS={len(vistas)}')

if __name__=='__main__': main()
