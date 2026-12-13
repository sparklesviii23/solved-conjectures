from fractions import Fraction as F
import itertools
from collections import defaultdict
zero=(0,)*4
class P(dict):
    def __init__(self,x=0):
        if isinstance(x,dict):super().__init__((k,t) for k,t in x.items() if t)
        else:super().__init__({zero:F(x)} if x else {})
    def __add__(self,z):
        R=defaultdict(F,self)
        for k,t in P(z).items():R[k]+=t
        return P(R)
    __radd__=__add__
    def __neg__(self):return P({k:-t for k,t in self.items()})
    def __sub__(self,z):return self+(-z)
    def __rsub__(self,z):return z+(-self)
    def __mul__(self,z):
        R=defaultdict(F);Z=P(z)
        for k,t in self.items():
            for j,u in Z.items():R[tuple(a+b for a,b in zip(k,j))]+=t*u
        return P(R)
    __rmul__=__mul__
    def __truediv__(self,z):return self*(1/F(z))
    def __pow__(self,n):
        R=P(1)
        for _ in range(n):R=R*self
        return R
    def deriv(self,t):
        out={}
        for i,v in self.items():
            if i[t]:
                j=list(i);j[t]-=1
                out[tuple(j)]=i[t]*v
        return P(out)
    def __call__(self,*x):
        table=[[1] for _ in range(4)]
        for t in range(4):
            for _ in range(max([0]+[k[t] for k in self])):table[t].append(table[t][-1]*x[t])
        return sum(v*table[0][i]*table[1][j]*table[2][k]*table[3][l] for (i,j,k,l),v in self.items())
X,Y,Z,D=[P({tuple(int(i==a) for i in range(4)):F(1)}) for a in range(4)]
def profiles(n,level):
    for i in range(n):yield [(i,F(1))]
    if level:
        for i in range(n):
            for j in range(i):
                for v in [-1,1]:
                    for w in ([1] if level==1 else [1,F(1,4),4]):yield [(i,F(1)),(j,F(v*w))]
def template(h,n,level,j=(0,0,0),A=None):
    if A is None:A=[X,Y,Z,D]
    x=A[:3];d=A[3];S=sum(x);chi=F(sum(j),3)
    r=[2*(y-F(1,4)) for y in x]
    yields=[S-1,d-F(2,9)]
    for k in range(1,h+1):
        yields.append(sum(a**k*(d-(1-b)/3) for a,b in zip(r,x)))
        yields.append(sum(a**k*(S-b-F(2,3)) for a,b in zip(r,x)))
    yields.extend([chi*(S-F(5,3)),sum(a*a for a in x)/3-F(1,6),P(chi-F(1,9)),d*(d-F(3,8)),sum((1-u)*a*a for u,a in zip(j,r))/12])
    L=[]
    for i in range(3):
        t=(d+S-1)/2-x[i-1]*x[i-2]
        u=(1-x[i-1])*(1-x[i-2])-d;N=x[i-1]*x[i-2]
        L.append([P(1),t,u-d,2*t*t-N*u,t*(u-2*d),u*u-4*u*d+d*d])
    for k in range(6):
        ls=[]
        if k==0:ls.append([P(jj-F(1,9)) for jj in j])
        elif k>=3:ls.append([P(1)]*3)
        for i in range(1,n+1):ls.append([a**i*((1-b) if k==0 else 1) for a,b in zip(r,j)])
        for pr in profiles(len(ls),level):
            t=[sum(ls[i][m]*v for i,v in pr) for m in range(3)]
            yields.append(sum(L[i][k]*t[i-1]*t[i-2] for i in range(3))/3)
    return list(map(P,yields))
def linear(p,c):return sum(u*F(v) for u,v in zip(p,c) if v)
if __name__=="__main__":
    import numpy as np
    from fit import features
    rng=np.random.default_rng(59)
    for k in [4,6]:
        d=np.load("solid%d.npz"%k)
        args=list(map(int,d['args']))
        z=d['coef']
        for j in [(0,0,0),(0,0,1),(1,1,1)]:
            p=template(*args,j)
            F0=linear(p,z)
            print(k,j,len(p),len(F0),np.max(np.array(list(F0)),axis=0))
            A=rng.uniform(size=(20,4))
            L=features(A,np.tile(j,(len(A),1)),*args)[0]
            vals=np.array([[float(f(*x)) for f in p]for x in A])
            assert len(p)==len(z)
            np.testing.assert_allclose(vals,L,atol=2.e-11)
