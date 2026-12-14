"""Ternary-palette derivative, directly on all four triples. Python 3, assertions enabled."""
from itertools import product
p=1009
I=next(x for x in range(p) if (x*x+1)%p==0)
L=next(x for x in range(p) if (x*x-2)%p==0)
def inv(x):return pow(x,-1,p)
def mul(x,y):
    a,b=x;c,d=y
    return a*c%p,(a*d+b*c)%p
def dot(A,B):return [mul(x,y) for x,y in zip(A,B)]
def without(V):
    s,t=map(sum,zip(*V))
    return [((s-x)%p,(t-y)%p) for x,y in V]
def raw(word):
    D=0
    for i in range(4):
        X=[(pow(I,j,p),j*pow(I,j,p)%p) for j in range(4) if j!=i]
        W=without(X);Y=W
        for b in word:
            for _ in range(b):Y=without(dot(X,Y))
            Y=dot(W,Y)
        D+=sum(q for a,q in dot(X,Y))
    return D%p
def stats(word):
    h=[0]
    for b in word:
        if b==1:h[-1]+=1
        else:h.append(0)
    e=[];d=[];s=1
    for x in h:
        s*=(-1)**x;e.append(s);d.append(s*(x==0))
    return e,d
def comparison(word,b):
    r=word.count(b);s=word.count(1)
    n=2+(b+1)*r+2*s
    if n%4==0 or r==0:return
    lam=L;mu=-lam;f=b-1
    z=(2-f*lam)*inv(2+f*lam)%p
    t=I*(2+f*lam)*(1 if b==4 else -1)%p
    C=sum(j*pow(I,j*n,p) for j in range(4))
    key=raw(word)*inv(C*pow(t,r,p)*pow(mu,s,p))%p
    e,d=stats(word)
    v,l=stats(word[::-1])
    R=sum((e[j]+v[j])*pow(z,j,p) for j in range(r))%p
    D=sum((d[j]+l[j])*pow(z,j,p) for j in range(1,r))%p
    N=sum(1 for j in d[1:-1] if j)
    if n%4==2:
        rhs=4*I*(1 if b==2 else -1)*inv(t)*R
    else:
        k=2 if b==2 else -2*inv(7)
        tm,tp=(2,2) if b==2 else ((18+8*L)*inv(49),(18-8*L)*inv(49))
        rhs=-2*I*(-(n%4==3)*(1+z)*inv(2)*R+k*D-(tm+(-1)**s*pow(z,r,p)*tp)*N)
    return (s,r,d[0]+l[0]),(key-rhs)%p,n%4
if __name__=='__main__':
    for b in (2,4):
        counts=[0]*4; data={}
        for m in range(1,11):
            for word in product((1,b),repeat=m):
                rec=comparison(word,b)
                if not rec:continue
                k,a,o=rec
                assert data.setdefault(k,a)==a,(b,k,a,data[k],word)
                counts[o]+=1
        print(b,counts,len(data))
