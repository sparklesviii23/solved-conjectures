"""Reconstruct missing conditional Parseval features on physical witness pairs."""
from pathlib import Path
import itertools,json,sys
import numpy as np
from scipy.optimize import linprog
def diagnostic(case,labels,summed):
    c=np.array(case['c'])
    R=np.array(case['R'][0])+1j*np.array(case['R'][1])
    Y=np.array(case['Y'][0])+1j*np.array(case['Y'][1])
    def at(k,i,j):
        Q=np.eye(3)-np.outer(R[k],R[k].conj())
        ph=R@Q.T
        B=Q@Y@Q
        m=3-c[k]
        values=[]
        for normalized in (False,True):
            H=B
            if normalized:
                H=(B@B)/np.maximum(B.trace(axis1=1,axis2=2).real,1e-14)[:,None,None]
            p=H.trace(axis1=1,axis2=2).real
            f=lambda i,j: m*np.vdot(ph[j],H[i]@ph[j]).real-p[i]
            values.append((f(i,j)+f(j,i))/2)
            assert abs(sum(c[l]*f(i,l) for l in range(len(c)) if l!=k))<1e-8
        return values,c[k]*c[i]*c[j]/(3*m*m)
    triples=set(itertools.permutations(labels)) if summed else [labels]
    vw=[at(*t) for t in triples if t[0]!=t[1] and t[0]!=t[2]]
    return np.average([v for v,w in vw],axis=0,weights=[w for v,w in vw])
def main(out):
    result={}
    for path in sorted(out.glob('*.npz')):
        f=np.load(path)
        casebook=json.loads(path.with_suffix('.json').read_text())
        labels=[json.loads(s) for s in f['labels']]
        W=f['weights']
        X=np.array([diagnostic(casebook[key],t,'summed' in path.stem) for key,*t in labels])
        A=f['rows'][:,:-1]
        loss=f['rows'][:,-1]
        vals=[]
        for k in range(2):
            mod=np.column_stack([A,X[:,k]])
            b=f['bounds'].tolist()+[(None,None)]
            sol=linprog(np.eye(1,len(b))[0],A_ub=mod,b_ub=-loss,bounds=b,method='highs')
            assert sol.success
            vals.append(sol.fun)
        # Largest fraction of dual objective from one row.
        idx=(W*loss).argmax()
        key,*t=labels[idx]
        R=np.array(casebook[key]['R'][0])+1j*np.array(casebook[key]['R'][1])
        x=abs(R[t].conj()@R[t].T)**2
        result[path.stem]=dict(count=len(W),dual_residual=(W@X).tolist(),support_only_tau_with_shift=vals,
              dominant=dict(case=key,labels=t,n=len(R),weight=W[idx],cost_contribution=W[idx]*loss[idx],
                            abs_squared_overlaps=x[np.triu_indices(3,1)].tolist()))
    print(json.dumps(result,indent=2))
if __name__=='__main__':main(Path(sys.argv[1]))
