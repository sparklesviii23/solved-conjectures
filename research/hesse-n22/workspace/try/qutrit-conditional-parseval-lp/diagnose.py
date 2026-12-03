"""Float tensor-product Parseval diagnostic on the dual, then on complete physical frames."""
import json,sys
from pathlib import Path
import numpy as np
import torch as T
from scipy.optimize import linprog
from run import rows,indices,Master,solve,scalar

def unpack(record):
    c=np.array(record['c'])
    return (c,*[np.array(record[v][0])+1j*np.array(record[v][1]) for v in ('R','Y')])

def tensors(c,R,Y,mode):
    n=len(c); ix=indices(n,T.device('cpu'))
    k,i,j=ix[1].numpy().T
    P=R[:,:,None]*R[:,None,:].conj()
    Q=np.eye(3)-P
    phi=np.einsum('kab,ib->kia',Q,R)
    u,v=phi[k,i],phi[k,j]
    dot=lambda a,b:np.einsum('ra,ra->r',a.conj(),b)
    apply=lambda op,b:np.einsum('rab,rb->ra',op,b)
    sk=Y.trace(axis1=1,axis2=2).real
    m=3-c[k]
    den=np.where(sk[k]>0,sk[k],1.)
    # E[D_i tensor D_j | k] = Q tensor Q / m^2. Two contractions.
    swap=(m*m*abs(dot(u,apply(Y[k],v)))**2-np.einsum('rab,rba->r',Y[k],Y[k]).real)/den
    product=(m*m*dot(u,apply(Y[k],u)).real*dot(v,apply(Y[k],v)).real-sk[k]**2)/den
    features=np.stack([swap,product],axis=-1)
    w=c[k]*c[i]*c[j]/(3*m*m)
    per_pivot=np.stack([w[k==a]@features[k==a] for a in range(n)])
    assert abs(per_pivot).max()<2e-8
    if mode==0:return features,[tuple(t) for t in ix[1].tolist()]
    grp=ix[3].numpy()
    summed=np.stack([np.bincount(grp,weights=w*v) for v in features.T],axis=-1)
    return summed/np.bincount(grp,weights=w)[:,None],ix[4]

def main(path):
    report={}
    for file in sorted(path.glob('*.npz')):
        src=np.load(file); rule,mode_name=file.stem.rsplit('-',1); mode=int(mode_name=='summed')
        book=json.loads(file.with_suffix('.json').read_text())
        labels=[json.loads(s) for s in src['labels']]
        by_case={}; complete=[]
        for key,record in book.items():
            c,R,Y=unpack(record)
            features,keys=tensors(c,R,Y,mode)
            by_case[key]=dict(zip(keys,features))
            flag=len(c)-1 if key.removeprefix('archive-').startswith(('trine-','tet-')) else None
            A,B,_,names,free=rows(*(T.as_tensor(v)[None] for v in (c,R,Y)),flag=flag)
            mat=scalar((A,B)[mode][0])
            complete.append(np.column_stack([mat[:,:-2],features,mat[:,-2 if rule=='Core-4' else -1]]))
        X=np.array([by_case[key][tuple(triple)] for key,*triple in labels])
        dual=src['weights']; raw=src['rows'];bounds=src['bounds'].tolist()
        dominant=int((dual*raw[:,-1]).argmax())
        key,*tri=labels[dominant]
        c,R,Y=unpack(book[key]); correlations=abs(R[tri].conj()@R[tri].T)**2
        support=[];casebook_tau=[]
        full=np.concatenate(complete)
        for cols in ([],[0],[1],[0,1]):
            b=bounds+[[None,None]]*len(cols)
            A=np.column_stack([raw[:,:-1],X[:,cols]])
            support.append(solve(np.column_stack([A,raw[:,-1]]),b)[0][0])
            m=len(bounds)
            sub=np.column_stack([full[:,:m],full[:,[m+j for j in cols]],full[:,-1]])
            casebook_tau.append(solve(sub,b)[0][0])
        report[file.stem]=dict(dual_moments=(dual@X).tolist(),support_tau=support,
             complete_frame_count=len(book),complete_row_count=len(full),complete_frame_tau=casebook_tau,
             dominant=dict(key=key,triple=tri,n=len(c),weight=dual[dominant],overlap2=correlations[np.triu_indices(3,1)].tolist()))
    print(json.dumps(report,indent=2))
if __name__=='__main__':main(Path(sys.argv[1]))
