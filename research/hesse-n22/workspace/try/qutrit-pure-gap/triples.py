"""Standard-library integer Bernstein subdivision for the opposite-edge test."""
from fractions import Fraction as Q
from math import comb,lcm
from itertools import product
if not __debug__: raise RuntimeError("Enable assertions")
class P(dict):
    @staticmethod
    def lift(x):
        return x if isinstance(x,P) else P({(0,0,0):Q(x)})
    def __add__(self,x):
        p=P(self)
        for k,v in P.lift(x).items():p[k]=p.get(k,0)+v
        return p
    __radd__=__add__
    def __neg__(self):return self*(-1)
    def __sub__(self,x):return self+(-x)
    def __rsub__(self,x):return -self+x
    def __mul__(self,x):
        p=P()
        for (i,j,k),v in self.items():
            for (a,b,c),w in P.lift(x).items():
                t=i+a,j+b,k+c
                p[t]=p.get(t,0)+v*w
        return p
    __rmul__=__mul__
    def __pow__(self,n):
        return P.lift(1) if n==0 else self*(self**(n-1))
def net(p):
    p={k:v for k,v in p.items() if v}
    shape=tuple(max(k[i] for k in p)+1 for i in range(3))
    den=lcm(*(v.denominator for v in p.values()))
    a=[int(den*p.get(k,0)) for k in product(*map(range,shape))]
    for n in shape:
        m=len(a)//n
        scale=lcm(*(comb(n-1,j) for j in range(n)))
        a=[sum(a[i+j*m]*comb(r,j)*(scale//comb(n-1,j)) for j in range(r+1))
           for i in range(m) for r in range(n)]
    return shape,a
def split(net):
    shape,a=net
    n=shape[0]
    m=len(a)//n
    left=[];right=[]
    for i in range(m):
        v=a[i::m]
        w=[]
        for r in reversed(range(n)):
            left.append(v[0]<<r)
            w.append(v[-1]<<r)
            v=[x+y for x,y in zip(v,v[1:])]
        right.extend(reversed(w))
    sh=shape[1:]+shape[:1]
    return (sh,left),(sh,right)
def prove():
    X=[Q(106,1000)+Q(894,1000)*P({k:Q(1)}) for k in [(1,0,0),(0,1,0),(0,0,1)]]
    x,y,z=X
    s=sum(X);d=3-s
    q=[1+t-Q(1,3)*s for t in X]
    V=sum((t-1)**2 for t in q)
    L=1-Q(1,7)*V
    H=Q(20094,10000)+Q(1,25)*V-sum((1-X[i])*q[i-1]*q[i-2] for i in range(3))
    g=lambda t:t*(5539+t*(-12782+t*(12724-4692*t)))
    R=3167-1920*d-sum(g(t)*(s-t-1)+246*t*t for t in X)
    C=1000+7315*(d-Q(174,100))
    F=Q(812,1000)**2*R*L*q[0]*q[1]*q[2]-C*H**2
    tests=[s-Q(9906,10000),4*x*y*z-(s-1)**2+Q(9,100000),H,R,-C,F]
    work=[(0,[net(t) for t in tests])]
    counts=[0]*6
    depth=0
    while work:
        level,A=work.pop()
        depth=max(depth,level)
        for i in range(3):
            if max(A[i][1])<0:
                counts[i]+=1
                break
        else:
            if min(A[3][1])>=0:
                if min(A[4][1])>=0:
                    counts[4]+=1
                    continue
                if min(A[5][1])>=0:
                    counts[5]+=1
                    continue
            if level>=60:raise ArithmeticError("unresolved")
            work.extend((level+1,child) for child in zip(*map(split,A)))
    print("PASS triples, leaf counts",counts,"maximum depth",depth)
    a=net(872-g(x))
    stack=[(0,a)]
    while stack:
        i,t=stack.pop()
        if min(t[1])<0:
            assert i<24
            stack.extend((i+1,b) for b in split(t))
    print("PASS g <= 872")
if __name__=="__main__":prove()
