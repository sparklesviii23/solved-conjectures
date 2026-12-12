"""Exact check of the weighted Gram identity with conditional moments and capacity slacks."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parent
sys.path[:0]=[str(ROOT),str(ROOT.parent/'qutrit-anchor-weights')]
import theorem
from theorem import *
from lift import allcols
def specs(M,t,kind,tilt):
    for p,q in [(1,1),(1,0),(0,1),(0,0)]:
        if tilt:yield 'tilt',t,True,p,q,0
        if M and kind>=1 and p>=q:
            yield 'low',t,True,p,q,0
            yield 'high',t,True,p,q,0
        if kind>=2 and p+q>=1:
            for j in range(3):
                if j==2 and q>p:continue
                yield 'capacity',max(t-2,6),False,p,q,j
def parameters2(data):
    a,M,v,d,h,S=parameters(data)
    ex,u,kind,tilt=data['extras']
    assert ex in (0,1,2,3) and u in (0,1) and kind in (0,1,2) and F(tilt)==0
    return a,M,v,d,h,S,ex,u,list(specs(M,data['dims'][5],kind,F(tilt)))
def sizes2(data):
    a,M,v,d,h,S,ex,u,extra=parameters2(data)
    yield from sizes(S)
    for name,D,scalar,p,q,j in extra:
        for k,g,it in blocks(D,scalar):yield len(it)
def operators2(a,M,d,h,z,ex,u):
    o,z0=allcols(a,M,d,h,ex,u)
    assert len(o)==len(z)==len(z0)
    A0=blank();W={k:blank() for k in axes}
    for size,S,H in zip(z,o,z0):
        for i in range(3):
            A0[1][i]=A0[1][i]+S[1][i]*size
            for k in axes:W[k][1][i]=W[k][1][i]+H[k][1][i]*size
    return A0,W
def addextra(W,a,M,R,extra,x,drop_trace=False):
    def put(p,q,i,H):
        if p>=q:
            U=W[p,q][1];U[i]=U[i]+H
        if q>=p:
            U=W[q,p][1];U[swap[i]]=U[swap[i]]+H.perm(swap)
    for name,D,scalar,p,q,j in extra:
        H=A()
        for k,g,it in blocks(D,scalar):
            mat=read_matrix(x,len(it))
            V=A()
            for l,b in enumerate(it):
                for m,f in enumerate(it):
                    z=mat[max(l,m)][min(l,m)]
                    if z:V=V+atom(k,g,b,f)*z
            H=H+V
        if name=='capacity':
            def ev(i):
                return H.c+sum((m*G[l,i]*G[i,k] for (k,l),m in H.B.items()),P())
            put(p,q,j,I*(H.tr()-ev(2)*(3*a)))
            put(p+1,q,j,I*(ev(0)*F(-1,3)))
            put(p,q+1,j,I*(ev(1)*F(-1,3)))
        else:
            assert scalar and name in ('low','high')
            if drop_trace:continue
            r=F(1) if name=='low' else R;sg=1 if name=='low' else -1
            put(p,q,2,H*((M-(1-a)*r)*sg))
            for u,v,i in [(p+1,q,0),(p,q+1,1)]:
                put(u,v,i,H*F(-sg,9))
                put(u,v,2,H*(F(sg,9)*r))
def recover(data,drop_trace=False):
    a,M,v,d,h,S,ex,u,extra=parameters2(data)
    alpha=(1-v)/3;R=1/alpha-2
    z=data['z'];g=data['gram'];scale=data['scale']
    assert all(type(h) is int for h in z+g) and type(scale) is int and scale>0 and z[-1]>0
    A0,W=operators2(a,M,d,h,z,ex,u)
    x=iter(g);accumulate(A0,W,alpha,S,x);addextra(W,a,M,R,extra,x,drop_trace)
    assert next(x,None) is None
    ordinary=max(correction(A0,alpha))
    err={k:correction(V,alpha) for k,V in W.items()}
    return a,M,v,ordinary,err
def charge2(err,R,w,upper):
    def sums(i,j):
        def power(k,s=False):
            if k==0:return 8*(R if s else 1)
            return 9*3**(k-1)*(upper if s else w)
        return [power(i,1)*power(j),power(i)*power(j,1),power(i)*power(j)]
    charge=F(0)
    for (i,j),es in err.items():
        charge+=sum(e*b for e,b in zip(es,sums(i,j)))*(1 if i!=j else F(1,2))
    return charge
def check2(data):
    a,M,v,ordinary,err=recover(data)
    R=3/(1-v)-2
    z=data['z'];scale=data['scale']
    w=1-a;m=M if M else w;upper=M if M else w*R
    charge=charge2(err,R,w,upper)
    net=63*m*z[-1]-F(81,2)*ordinary*w*w*upper-charge
    print('v',v,'anchor',a,'M',M,'ordinary',float(ordinary/scale),'mixed charge',float(charge/scale),'net',net/scale,'decimal',float(net/scale),flush=True)
    assert net>0
    return net/scale
if __name__=='__main__':check2(load(sys.argv[1]))
