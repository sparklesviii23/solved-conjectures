"""Independent exact checks for the one-exception formulas. Python 3.10+."""
from itertools import product
from random import Random
from math import comb,prod
p=1009
def inv(x):return pow(x,-1,p)
def addpoly(x,y,N):return [(x[i]+y[i])%3 for i in range(N)]
def mul(x,y,N):return [sum(x[i]*y[k-i]for i in range(k+1))%3 for k in range(N)]
def powseries(n,c,N):
    return [(comb(n,k) if n>=0 else (-1)**k*comb(-n+k-1,k))*(-c)**k%3 for k in range(N)]
def v3(n):
    assert n
    t=1
    while n%3==0:t*=3;n//=3
    return t
def span(a):
    nz=[i for i,x in enumerate(a)if x]
    if not nz:return
    lo,hi=nz[0],nz[-1]
    a=a[lo:hi+1]
    d=len(a)-1
    L=v3(a[0])+v3(a[-1])if d else 0
    N=L+1
    H=[[1]+[0]*L for _ in range(4)]
    for i,t in enumerate(a):
        w=t-1+(i==0)+(i==d)
        H=[mul(h,powseries(w,c,N),N) for c,h in enumerate(H)]
        S=[sum(s)%3 for s in zip(*H)]
        H=[[(x-y)%3 for x,y in zip(S,h)]for h in H]
    assert not any(S[:L]) and S[L]
def paths(m):
    V=[()]
    for i in range(m):
        V=[u+(x,)for u in V for x in range(4)if not u or x!=u[-1]]
    return V
def action(q):
    x=[pow(q,i,p)for i in range(4)]
    W=[(sum(x)-s)%p for s in x]
    if 0 in W:return
    for l in range(2,p):
        Y=[(s+l*w)%p for s,w in zip(x,W)]
        if 0 in Y:continue
        f=list(map(inv,Y))
        if sum(s*t for s,t in zip(x,f))%p!=1:continue
        def T(g):
            z=[s*t%p for s,t in zip(x,g)]
            return [(sum(z)-u)*inv(w)%p for u,w in zip(z,W)]
        assert T(f)==[l*h%p for h in f]
        return x,W,l,f,T
def spot(act,P,h,r,w,w2):
    x,W,l,f,T=act
    n=len(w)-1
    a=[pow(s,r,p)for s in W]
    J=sum(b*c*d*z for b,c,d,z in zip(x,W,f,a))%p
    A=[]
    for j in range(n+1):
        A.append(sum(b*c*d*d*z for b,c,d,z in zip(x,W,f,a))%p)
        a=T(a)
    F=G=0
    for d in P:
        z=prod(x[c]*pow(W[c],r*(i==h)-1+(i==0)+(i==n),p)%p for i,c in enumerate(d))%p
        b=sum(u*f[c]for u,c in zip(w,d))%p
        c=sum(u*f[c]for u,c in zip(w2,d))%p
        F+=z*b
        G+=z*(b*b-c*c)
    assert F%p==J*sum(u*pow(l,abs(i-h),p)for i,u in enumerate(w))%p
    def signed(v):
        return [(v[h-i]if h>=i else 0)-(v[h+i]if h+i<=n else 0)for i in range(n+1)]
    b,c=map(signed,(w,w2))
    rhs=sum((b[i]-c[i])*(b[j]+c[j])*pow(l,abs(i-j),p)
           *(A[min(i,j)]-pow(l,2*min(i,j),p)*A[0])
           for i,j in product(range(1,n+1),repeat=2))
    assert (2*G-rhs)%p==0
    if r==1:assert J*(l-1)%p==sum(b*c for b,c in zip(x,W))%p
def poles():
    # Exact reductions w^2=-w-1 and t^3=t^2+1.
    # Positive characteristic spot-check of the leading factors;
    # nonvanishing at the actual algebraic poles is proved in the note.
    tests=0
    for w in range(2,p):
        if (w*w+w+1)%p:continue
        f0=inv(1+w*w);f3=inv(1+w)
        assert (f0+w*w)%p==0 and (f3+w)%p==0
        assert (f0*f0*w*w+f3*f3+(w+w*w)*inv(w*w)+2*w)%p==0
        for r in range(-30,0):
            assert (pow(w,r+1,p)+w*w)%p and (pow(w,r+1,p)+w)%p
            tests+=1
    for t in range(1,p):
        if (t**3-t**2-1)%p:continue
        x=[pow(-t,i,p)for i in range(4)]
        W=[(sum(x)-s)%p for s in x]
        assert W[1]==0
        for k in [-1]+list(range(1,31)):
            A=sum(x[i]*pow(W[i],k,p)for i in (0,2,3))
            B=sum(x[i]**2*pow(W[i],k,p)for i in (0,2,3))
            assert A%p==pow(1+t,k,p)*((1-2*(k%2))*(1+pow(t,k+2,p))-pow(t,3-k,p))%p
            assert B%p==pow(1+t,k,p)*((1-2*(k%2))*(1+pow(t,k+4,p))+pow(t,6-k,p))%p
            tests+=1
    assert tests>60
    return tests
def main():
    rng=Random(51216)
    for j in range(1000):
        a=[rng.randrange(-10,11)for _ in range(rng.randrange(1,13))]
        span(a)
    acts=[v for q in range(2,35)if (v:=action(q))]
    assert acts
    checks=0
    for m in range(2,8):
        P=paths(m)
        for r in [-7,-2,-1,1,2,3,7,12]:
            for h in range(m):
                u=[rng.randrange(1,13)for i in range(m)]
                v=u[:]
                for i in range(1,min(h,m-1-h)+1):
                    v[h-i]=rng.randrange(u[h-i]+u[h+i]+1)
                    v[h+i]=u[h-i]+u[h+i]-v[h-i]
                spot(rng.choice(acts),P,h,r,u,v)
                checks+=1
    print("signed content, moment, pole spot checks",1000,checks,poles())
if __name__=="__main__":main()
