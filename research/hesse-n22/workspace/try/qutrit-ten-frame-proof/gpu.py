import torch as T, itertools, json, numpy as np
from pathlib import Path
def run(data):
    assert 'RTX PRO 6000' in T.cuda.get_device_name()
    def Z(v):return T.view_as_complex(T.tensor(v,dtype=T.float64,device='cuda').contiguous())
    r=Z(data['r']);c=T.tensor(data['c'],dtype=T.float64,device='cuda')
    archive=np.load('whole-frame-budget/cases.npz');i=list(archive['names']).index(data['name'])
    assert np.array_equal(archive[f'{i}R'],r.cpu().numpy()) and np.array_equal(archive[f'{i}c'],c.cpu().numpy())
    E=T.eye(3,dtype=r.dtype,device='cuda')
    def P(v):return T.outer(v,v.conj())/v.abs().square().sum()
    Q=T.stack([E-P(v) for v in r]);M=T.zeros_like(Q)
    for t,choices in zip(itertools.combinations(range(len(r)),3),data['rows']):
        X=r[list(t)].T;mass=c[list(t)].prod()*T.linalg.det(X).abs()**2
        for k,w,v in choices:
            weight=mass*w/sum(entry[1] for entry in choices)
            if k==162:
                u,_,vh=T.linalg.svd(X);U=u@vh
                for j,a in enumerate(t):M[a]+=weight*P(U[:,j])
            else:
                j=k//54;a,b,d=[t[(j+h)%3] for h in range(3)]
                B=P(Q[a]@Z(v));M[b]+=weight*B;M[d]+=weight*(Q[a]-B)
    result=T.linalg.eigvalsh(Q@M@Q/c[:,None,None])[:,-1].tolist()
    print('TEN_RESULT',data['name'],T.cuda.get_device_name(),result,max(result))
