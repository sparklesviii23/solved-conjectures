"""Exact simultaneous-column bound for any ququart SIC."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb,lcm,isqrt
if not __debug__:raise ValueError("assertions required")
class P(dict):
    @staticmethod
    def lift(x):
        return x if isinstance(x,P) else P({(0,0,0,0):Q(x)})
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
        for (i,j,k,l),v in self.items():
            for (a,b,c,d),w in P.lift(x).items():
                t=i+a,j+b,k+c,l+d
                p[t]=p.get(t,0)+v*w
        return p
    __rmul__=__mul__
    def __pow__(self,n):
        return P.lift(1) if n==0 else self*(self**(n-1))
def exps(d):
    return [(a,b-a-1,c-b-1,d+2-c) for a,b,c in combinations(range(d+3),3)]
def split(poly,i,j):
    # x_i = u_i + u_j/2, x_j = u_j/2
    out=P()
    for k,v in poly.items():
        for h in range(k[i]+1):
            t=list(k); t[i]-=h; t[j]+=h
            t=tuple(t)
            out[t]=out.get(t,0)+v*comb(k[i],h)*Q(1,2**t[j])
    return out
def make():
    X=[P({k:Q(1)}) for k in reversed(exps(1))]
    w=[sum(X[i:]) for i in range(4)]
    T=(1+3*Q(7825,10000))*Q(1,4)*sum(w)**2
    A=Q(1,2)*(T-sum(t*t for t in w))
    B=Q(4,5)*sum(i*i*j*j for i,j in combinations(w,2))
    r=w[0]*w[1]*w[2]*w[3]
    W=[(w[i-1]*w[i-2]*w[i-3])**2 for i in range(4)]
    co={14:346350,24:702248,25:1419631,26:1474272,27:418163,28:1276962,29:448650,30:435623,31:640863,32:361365,33:137448,34:16898}
    M=P({exps(4)[i]:Q(v,10**6) for i,v in co.items()})
    N=Q(3147,10**6)*X[0]**6
    pol=[-(A*A-B)**2+M*(B-A*A+Q(12,5)*r)-N*A,
          (8*T*A-4*(A*A-B))*r,-4*r**2]+[4*T*t for t in W]
    cells=[pol]
    for i,j in [(2,3),(1,3),(0,3)]:
        cells=[[split(p,u,v) for p in cell] for cell in cells for u,v in [(i,j),(j,i)]]
    for cell in cells:
        for k in exps(8):
            row=[p.get(k,Q(0)) for p in cell]
            den=lcm(*(x.denominator for x in row))
            yield tuple(int(den*x) for x in row)
def prove():
    count=0;worst=0
    for row in set(make()):
        a,b,c,*W=row
        assert c<=0 and min(W)>=0 and W==sorted(W)
        stack=[(Q('.5075'),Q('.579'),Q('-.78'),Q('.30'))]
        while stack:
            l,r,u,v=stack.pop();count+=1
            u=max(u,Q('-.777'))
            v=min(v,3*r-Q('1.44'))
            if u>v:continue
            D=l*(Q('.4')-Q('.26')*v)
            high=r*(Q('.4')-Q('.26')*u)
            floor=Q('1.46')*D
            m=Q('1.44')+u
            if 3*floor>Q('1.44')+v:continue
            assert D>Q('.16')
            w,x,y,z=W
            # At least one face equals the maximum. Bound weighted partial sums.
            p1=max(floor,m-2*r)
            p2=max(2*floor,m-r)
            val=a+b*Q(isqrt(int(10**16*D)) if b>=0 else isqrt(int(10**16*high))+1,10**8)+c*high+w*l+x*m+(y-x)*p2+(z-y)*p1
            if val>0:continue
            if max(r-l,v-u)<Q(1,10**7):raise ArithmeticError(row,tuple(map(float,(l,r,u,v,val))))
            if 4*(r-l)>v-u:
                t=(l+r)/2
                stack.extend([(l,t,u,v),(t,r,u,v)])
            else:
                t=(u+v)/2
                stack.extend([(l,r,u,t),(l,r,t,v)])
    print("PASS 8 chambers, 165 coefficients each, boxes",count)
if __name__=="__main__":prove()
