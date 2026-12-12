"""Show that marks and separating observables use directions seen by the cone."""
from bands import *
from faces import matrix,info
import numpy as np
from math import gcd,lcm
class Space:
    def __init__(self):
        d=info('p',3)
        ix=self.ix={freeze(k):i for i,k in enumerate(d['keys'])}
        self.piv={}
        self.S=set()
        S=np.array([k[2] in [2,3,4] and k[3]==0 for k in d['keys']])
        T=matrix('p',3)
        p=0;number=0
        for i,k in enumerate(d['names']):
            n=d['sizes'][i];q=p+n*(n+1)//2
            if (k[0]=='harm' and k[1][0]=='s') or (k[0]!='harm' and k[1]=='S'):
                for j in range(p,q):
                    a,b=T.indptr[j:j+2]
                    if b>a and np.all(S[T.indices[a:b]]):
                        h=dict(zip(map(int,T.indices[a:b]),map(int,T.data[a:b])))
                        self.insert(h)
                        number+=1
            p=q
        print("scalar entries",number,"rank",len(self.piv),flush=True)
    def insert(self,h,create=True):
        while h:
            k=max(h);a=h[k]
            if k not in self.piv:
                if create:self.piv[k]=h
                return False
            v=self.piv[k]
            b=v[k]
            r=gcd(a,b);a//=r;b//=r
            if b!=1:h={j:z*b for j,z in h.items()}
            for j,z in v.items():
                t=h.get(j,0)-a*z
                if t:h[j]=t
                elif j in h:del h[j]
        return True
    def in_span(self,H):
        scale=lcm(*(x.denominator for x in H.values() if x))
        try:
            d={self.ix[k]:int(x*scale) for k,x in H.items() if x}
        except KeyError:return False
        return self.insert(d,False)
    def term(self,e,H):
        return self.in_span(term(e,H))
def put(A,B,d=1):
    for k,t in B.items():A[k]=A.get(k,0)+d*t
def mnu(r):
    a={}
    put(a,term((r,0,0),m.I),Q(81*5,56*6))
    x=m.G[1,2]*m.G[2,1]
    put(a,term((r,1,1),m.I*(x*x-1)))
    put(a,term((r+1,1,0),m.I*(m.xx*m.xx-1)),Q(2,7))
    return a
def mcol(r):
    a={}
    put(a,term((r,0,0),m.I),Q(81,56))
    put(a,term((r,1,1),m.I),-1)
    put(a,term((r+1,1,0),m.I),Q(-2,7))
    return a
if __name__=="__main__":
    S=Space()
    for r in range(3):print('power',r,'normalization',S.term((r,0,0),m.I),'defect',S.in_span(mnu(r)),'collision',S.in_span(mcol(r)))
    for e in sorted(m.E):
        h=m.I;test=[]
        for i in range(7):
            test.append(int(S.term(e,h)))
            h=h*m.xx
        print(e,test,flush=True)
