"""© 2026 Vlad-Andrei Pomirleanu. Separate incremental reservation pool."""
import cloud as c
import json,sys,fcntl
from decimal import Decimal
from pathlib import Path

lock=open('results/cloud.lock','a')
fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
c.state=json.loads(c.ledger.read_text())
c.jobs=c.state['jobs']
mode=sys.argv[1]
if mode=='billing':
    c.idle()
    c.reconcile()
else:
    gpu,timeout=sys.argv[2],int(sys.argv[3])
    if mode!='gate':
        assert json.load(open('results/v6_gate.json'))['passed']
    spec=dict(mode=mode,**(json.loads(sys.argv[4]) if len(sys.argv)>4 else {}))
    if mode=='fold':
        runs=json.loads(Path('results/phase2_folding.json').read_text())['runs']
        spec['noise']={tag:run['stock_dense']['initial_noise'] for tag,run in runs.items()}
    if mode=='bench':
        data=json.loads(Path('results/phase3_benchmark.json').read_text())[gpu.split('-')[0]]
        spec['early']=data['early']
        spec['cases']=[[r['n'],r['method']] for r in data['rows']
                       if r.get('message')=='Nonfinite output' and r['depth']==48
                       and r['dtype']=='torch.float16' and r['method']!='dense']
    c.launch('tests/test_v6_exact.py' if mode=='gate' else 'experiments/exp4_v6_real_eval.py',6,gpu,timeout,spec)
