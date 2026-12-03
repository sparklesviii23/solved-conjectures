"""Export an exact-replay candidate restricted to the active sampled rows."""
import json,sys
from pathlib import Path
import numpy as np
from verify_rows import check
from scipy.optimize import linprog
out=Path(sys.argv[1])
docs={}
for path in sorted(out.glob('*.npz')):
    f=np.load(path)
    A=f['rows'][:,:-1]; b=f['rows'][:,-1]; bd=f['bounds']
    free=np.flatnonzero(bd[:,0]==-np.inf).tolist()
    fixed=np.flatnonzero(bd[:,1]==0).tolist()
    # A globally used column can vanish identically on this restricted support.
    objective=np.eye(1,len(bd))[0]
    restricted=linprog(objective,A_ub=A,b_ub=-b,bounds=bd,method='highs-ds')
    assert restricted.success
    cols=np.flatnonzero((abs(restricted.x)>1e-8)|(bd[:,0]==-np.inf)).tolist()
    doc=dict(rows=f['rows'].tolist(),basis=cols,free=free,fixed=fixed,labels=[json.loads(s) for s in f['labels']])
    v,w=check(doc)
    docs[path.stem]=doc
    # Greedy deletion tests target infeasibility independently of preserving the optimum.
    selected=list(range(len(b)))
    for j in sorted(selected,key=lambda j:f['weights'][j]):
        keep=[i for i in selected if i!=j]
        sol=linprog(objective,A_ub=A[keep],b_ub=-b[keep],bounds=bd,method='highs-ds')
        assert sol.success
        if sol.fun>1/12+1e-7:
            selected=keep
    sub=linprog(objective,A_ub=A[selected],b_ub=-b[selected],bounds=bd,method='highs-ds')
    cols=np.flatnonzero((abs(sub.x)>1e-8)|(bd[:,0]==-np.inf)).tolist()
    target=dict(rows=f['rows'][selected].tolist(),basis=cols,free=free,fixed=fixed,labels=[doc['labels'][i] for i in selected])
    tv,_=check(target)
    target['deletions']=[]
    for j in selected:
        keep=[i for i in selected if i!=j]
        bounds=bd.copy()
        bounds[0]=[1/12-1e-6,1/12-1e-6]
        # Select a small-norm feasible point to keep rounding errors below the strict margin.
        eye=np.eye(len(bd))
        M=np.vstack((np.column_stack((A[keep],np.zeros(len(keep)))),
                     np.column_stack((eye,-np.ones(len(bd)))),
                     np.column_stack((-eye,-np.ones(len(bd))))))
        sol=linprog(np.r_[np.zeros(len(bd)),1],A_ub=M,b_ub=np.r_[-b[keep]-1e-6,np.zeros(2*len(bd))],
                    bounds=[*bounds,(0,None)],method='highs',
                    options={'primal_feasibility_tolerance':1e-9})
        assert sol.success
        target['deletions'].append(sol.x[:-1].tolist())
    doc['threshold_support']=target
    print(path.stem,len(b),float(v),'threshold',len(selected),float(tv))
(out/'exact_rows.json').write_text(json.dumps(docs))
