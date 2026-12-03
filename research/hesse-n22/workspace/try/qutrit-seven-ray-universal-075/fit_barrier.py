"""Fit an all-cost simulator and a separating cost for the finite 56-basis family."""
from seeds import *
from fit_certificate import blocks
from game import master,lift
from lib56 import bases56
from math import sqrt
from itertools import combinations
S=10**11
def enc(z):
    z=np.asarray(z)
    return np.stack((np.rint(S*z.real),np.rint(S*z.imag/sqrt(3))),axis=-1).astype('int64').tolist()
def dec(x):
    a=np.array(x);return (a[...,0]+1j*sqrt(3)*a[...,1])/S
def fit():
    r=unpack(next(c['r'] for c in json.loads((ROOT/'seeds.json').read_text()) if c['name']=='fail56-0'))
    z=enc(r);r=unit(dec(z));b=bases56(r);score,y=master(r,b,1/12)
    cost=lift(r,y)+.000001*np.eye(3);k,w=kappa_star(r);w=np.maximum(w,0);w=w/w.sum();w=np.round(w*S).astype('int64')
    ev=np.linalg.eigvalsh(np.einsum('i,ij,ik->jk',w/S,r,r.conj()))
    m=(ev[-1]/2+ev[0])/2
    checks=[];amin=1
    for q,T in enumerate(list(combinations(range(7),3))+list(combinations(range(7),2))):
        cols=list(r[list(T)])
        if len(T)==2:
            norm=np.cross(cols[0],cols[1]).conj();cols.append(norm/np.linalg.norm(norm))
        A=np.array(cols).T
        u,s,v=np.linalg.svd(A);H=(v.conj().T*s)@v
        amin=min(amin,s.min());checks.append(dict(U=enc(b[q]),H=enc(H),A=enc(A)))
    out=dict(z=z,scale=S,w=w.tolist(),floor=round(m*S),cost=enc(cost),basis=checks,blocks=blocks(r,.79))
    candidates=[]
    Y=lift(r,y)
    for it,T in enumerate(combinations(range(7),3)):
        for a,b0 in combinations(range(3),2):
            B0=b[it];plane=B0[:,[a,b0]];_,E=np.linalg.eigh(plane.conj().T@(Y[T[a]]-Y[T[b0]])@plane)
            rot=np.eye(3,dtype=complex);rot[np.ix_([a,b0],[a,b0])]=E
            U=B0@rot
            pay=sum(np.trace(Y[i]).real/12-np.vdot(U[:,k],Y[i]@U[:,k]).real for k,i in enumerate(T))
            candidates.append((pay,it,a,b0,enc(rot)))
    pay,it,a,b0,E=max(candidates,key=lambda x:x[0])
    out['adapt']=dict(index=it,axes=[a,b0],rotation=E)
    print('one polar Givens response',pay,it,a,b0)
    (ROOT/'library-barrier.json').write_text(json.dumps(out,separators=(',',':')))
    print('float',score,k,amin,len(out['blocks']))
if __name__=='__main__':fit()
