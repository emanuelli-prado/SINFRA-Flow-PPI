"""Testes mínimos de integridade da entrega SINFRA Flow (não avalia YOLO operacionalmente)."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,sys,json,csv,math

ROOT=Path(__file__).resolve().parents[1]
checks=[]
def check(name,cond):
    checks.append((name,bool(cond)))
    print(('OK' if cond else 'FALHOU')+' | '+name)

required=[
'README.md','STATUS_PUBLICACAO_E_TREINO.md','requirements.txt','etl/etl_sinfra_flow.py',
'notebooks/PPI_SINFRA_Flow_UNIFICADO_USP.ipynb',
'saida/dashboard_sinfra_flow_SINTETICO.html',
'saida/comparacao_baseline_modelo_SINTETICO.csv',
'saida/comparacao_estrategias_SINTETICO.csv',
'piloto_usp/resultados_reais/protocolo_split_PORTATIL.csv',
'piloto_usp/resultados_reais/avaliacao_teste_real.csv',
'piloto_usp/resultados_reais/comparacao_baseline_yolo_REAL.csv',
'scripts/auditar_resultados_usp.py'
]
check('arquivos principais presentes',all((ROOT/f).is_file() for f in required))
with TemporaryDirectory(prefix='sinfra_verify_') as tmp:
    subprocess.run([sys.executable,str(ROOT/'etl/etl_sinfra_flow.py'),'--saida',tmp],check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
    import pandas as pd
    generated=pd.read_csv(Path(tmp)/'base_analitica_sintetica.csv')
    existing=pd.read_csv(ROOT/'dados/base_analitica_sintetica.csv')
    checksame=generated.equals(existing)
    check('ETL reproduz 240 eventos e base distribuída',len(generated)==240 and checksame)
    vistas=pd.read_csv(Path(tmp)/'vistas_sinteticas.csv')
    check('ETL produz 960 vistas',len(vistas)==960)

import pandas as pd
comp=pd.read_csv(ROOT/'saida/comparacao_estrategias_SINTETICO.csv')
vals=dict(zip(comp.estrategia,comp.beneficio_esperado))
check('comparação com 3 estratégias',len(vals)==3 and all(k in vals for k in ['Mochila 0/1','Regra: maior benefício','Regra: benefício/minuto']))
check('resultado mochila compatível com CSV', math.isclose(vals['Mochila 0/1'],187.3151,abs_tol=.0001))
real=pd.read_csv(ROOT/'piloto_usp/resultados_reais/comparacao_baseline_yolo_REAL.csv')
check('piloto real consta separado e pior que baseline',len(real)==2 and float(real.MAE_contagem_teste.iloc[1])>float(real.MAE_contagem_teste.iloc[0]))

with (ROOT/'notebooks/PPI_SINFRA_Flow_UNIFICADO_USP.ipynb').open() as f:nb=json.load(f)
source='\n'.join(''.join(c['source']) for c in nb['cells'])
check('EDA: nulos, distribuição de y e 3 X versus y', all(s in source for s in ['base.isna().sum()','divergencia_media','nitidez_media','iluminacao_media','Distribuição do alvo']))
check('piloto USP desativado por padrão','EXECUTAR_VALIDACAO_REAL = False' in source)
check('posicionamento professor documentado', 'compreensível o uso de dados sintéticos no nosso caso' in (ROOT/'documentacao/POSICIONAMENTO_PROFESSOR_E_ESCOPO.md').read_text())
check('sem arquivos de credenciais no projeto',not list(ROOT.rglob('.env')))
fail=[name for name,ok in checks if not ok]
if fail:
    print('Falhas:',fail)
    sys.exit(1)
print(f'VERIFICACAO_MINIMA_APROVADA={len(checks)}_ITENS')
