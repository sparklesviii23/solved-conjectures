"""Write worst frame indices, diagnostics and size-by-cut visibility table."""
from pathlib import Path
import numpy as np
import json,csv
HERE=Path(__file__).resolve().parent
cuts=(0,43253/1586506,.05,.08)
rules=('F1','G1','CAY','Core-4')
rows=[]
for n in (4,5,6,7,8,9,10,12):
    batch=json.loads((HERE/f'n{n}.json').read_text())
    for i,r in enumerate(batch):
        R=np.array(r['re'])+1j*np.array(r['im'])
        c=np.array(r['c'])
        assert min(c)>0 and np.linalg.norm(R.conj().T@(c[:,None]*R)-np.eye(3))<1e-8
        assert r['lower']<=r['axis']+1e-8
        for v,y in r['rules'].values():
            y=np.array(y)
            assert np.isfinite(v) and np.min(y[:,0]-np.linalg.norm(y[:,1:],axis=1))>-1e-8
            assert abs(2*c@y[:,0]-1)<1e-8
        rows.append((n,i,r))
table=[]
witness=[]
for cut in cuts:
    for size in (4,5,6,7,8,9,10,12,'all'):
        eligible=[(n,i,r) for n,i,r in rows if (size=='all' or size==n) and r['lower']>=cut]
        line=dict(status='float',cut=cut,n=size,eligible=len(eligible))
        for k in rules:
            n,i,r=min(eligible,key=lambda a:a[-1]['rules'][k][0])
            v,y=r['rules'][k]
            y=np.array(y)
            s=2*y[:,0]
            rad=np.linalg.norm(y[:,1:],axis=1)
            c=np.array(r['c'])
            j=int(np.argmax(c*s))
            line[k]=round(v,9)
            witness.append(dict(status='float',cut=cut,size=size,rule=k,n=n,record=i,v=v,margin=v-.75,
                c_min=min(c),spectrum=r['M2'],J_lower=r['lower'],J_upper=r['axis'],
                principal_cost_label=j,weighted_trace_share=(c*s)[j],cost_eigs_at_label=[y[j,0]-rad[j],y[j,0]+rad[j]]))
        table.append(line)
    print(table[-1])
with (HERE/'grid.csv').open('w') as f:
    writer=csv.DictWriter(f,fieldnames=table[0]);writer.writeheader();writer.writerows(table)
(HERE/'witness_index.json').write_text(json.dumps(witness,indent=2))
for r in witness:
    if r['cut']==cuts[1] and r['size']=='all':
        print(r['rule'],'n',r['n'],'row',r['record'],'c_min',r['c_min'],'J',r['J_lower'],r['J_upper'],'share',r['weighted_trace_share'])
