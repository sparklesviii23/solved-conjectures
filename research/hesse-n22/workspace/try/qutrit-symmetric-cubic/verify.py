"""Exact coefficient audit, bidegrees (3,3) and (4,1), no packages."""
from collections import Counter, defaultdict
from functools import reduce
from itertools import product, permutations, combinations_with_replacement
from math import gcd, factorial as fac, prod
if not __debug__:raise RuntimeError('Assertions required')
A=range(3)
def add(*d):
    s=Counter()
    for x in d:s.update(x)
    return {i:v for i,v in s.items() if v}
def scale(x,c):
    return {i:v*c for i,v in x.items() if v*c}
def at(x,k,d):
    return x[:k]+(x[k]+d,)+x[k+1:]
def times(x,y):
    s=Counter()
    for a,v in x.items():
        for b,w in y.items():
            s[tuple(i+j for i,j in zip(a,b))]+=v*w
    return dict(s)
def diff(x,k):
    return {at(a,k,-1):v*a[k] for a,v in x.items() if a[k]}
def bar(x):
    return {a[3:]+a[:3]:v for a,v in x.items()}
def mono(*idx):
    return {tuple(idx.count(k) for k in range(6)):1}
def lap(x):
    return add(*(diff(diff(x,i),i+3) for i in A))
Z=add(*(mono(i,i+3) for i in A))
def harm(x,m,n):
    if (m,n)==(2,2):coeff=[40,-8,1]
    if (m,n)==(3,3):coeff=[1260,-180,15,-1]
    if (m,n)==(4,1):coeff=[6,-1]
    out={}
    for k,i in enumerate(coeff):
        s=x
        for _ in range(k):s=times(s,Z)
        out=add(out,scale(s,i))
        x=lap(x)
    assert not lap(out)
    return out
def basis():
    # 2+2 monomials modulo Z times the 1+1 monomials
    for i,j in combinations_with_replacement(A,2):
        for k,l in combinations_with_replacement(A,2):
            if j==l==2:continue
            u=harm(mono(i,j,k+3,l+3),2,2)
            norm=reduce(gcd,u.values())
            # Scale by four so the tensor entries are integers.
            yield {a:4*v//norm for a,v in u.items()}
def mat(x):
    out={}
    for i,j,k,l in product(A,repeat=4):
        a=next(iter(mono(i,j,k+3,l+3)))
        u=x.get(a,0)
        if u:
            val,v=divmod(u,(2-(i==j))*(2-(k==l)))
            assert v==0
            out[3*i+j,3*k+l]=val
    return out
def tr(x):return sum(u for (i,j),u in x.items() if i==j)
def mul(x,y):
    s=Counter()
    for (i,k),v in x.items():
        for (l,j),w in y.items():
            if k==l:s[i,j]+=v*w
    return {a:v for a,v in s.items() if v}
def t2(x):
    s=Counter()
    for (i,j),v in x.items():
        if i%3==j%3:s[i//3,j//3]+=v
    return {a:v for a,v in s.items() if v}
def pt(x):
    return {(i-i%3+j%3,j-j%3+i%3):v for (i,j),v in x.items()}
def mirror(x):
    return {(j,i):v for (i,j),v in x.items()}
def dot(x,y):
    if len(x)>len(y):x,y=y,x
    return sum(v*y.get(k,0) for k,v in x.items())
P=add({(i,i):1 for i in range(9)},
      {(i*3+j,j*3+i):1 for i,j in product(A,repeat=2)})
def tensors(x,y):
    a=mat(x);b=mat(y)
    d2=mul(a,b)
    def sym(m):return mul(mul(P,m),P)  # 4 times the double symmetrization
    U,V=sym(d2),sym(pt(mul(pt(a),pt(b))))
    w=t2(d2)
    g=add(*(times(diff(x,i),diff(y,i+3)) for i in A))
    terms=[]
    for i,j,k in permutations(A):
        eps=1 if (j-i)%3==1 else -1
        for l in A:
            q=times(diff(diff(x,l),j+3),diff(diff(y,k+3),l+3))
            terms.append({at(a,i,1):eps*v for a,v in q.items()})
    return d2,w,U,V,harm(g,3,3),harm(add(*terms),4,1)
def fweight(x):
    return {a:v*prod(map(fac,a)) for a,v in x.items()}
def build():
    B=list(basis())
    assert len(B)==27 and all(not t2(mat(x)) for x in B)
    rev=[B.index(bar(x)) for x in B]
    pairs=list(combinations_with_replacement(range(len(B)),2))
    t={(i,j):tensors(B[i],B[j]) for i in range(len(B)) for j in range(len(B))}
    H={};K={}
    for i,j in pairs:
        R=t[i,j] if i==j else [add(a,b) for a,b in zip(t[i,j],t[j,i])]
        D,W,U,V,G,J=R
        assert tr(D)==tr(W)
        def op(B):return B,t2(B),tr(B)
        H[i,j]=(tr(D),W,op(U),op(V),G,J)
    def back(Y):
        u,v,w=Y
        return mirror(u),mirror(v),w
    for (i,j),(c,W,U,V,G,J) in H.items():
        VJ=H[tuple(sorted((rev[i],rev[j])))][-1]
        K[i,j]=(c,mirror(W),back(U),back(V),fweight(bar(G)),fweight(VJ))
    out=defaultdict(Counter)
    def inner(A,B):
        u,v,w=A
        x,y,z=B
        return 10*dot(u,x)-8*dot(v,y)+w*z # 160 times inner product
    for q,(a,W,U,V,G,J) in H.items():
        for u,(b,X,Y,T,L,M) in K.items():
            v=out[tuple(sorted(q+u))]
            v[0]+=a*b
            v[1]+=dot(W,X)
            v[2]+=inner(U,Y)
            v[3]+=inner(V,T)
            v[4]+=inner(U,T)
            v[5]+=dot(G,L)
            v[6]+=dot(J,M)
    return [tuple(x[j] for j in range(7)) for x in out.values()]
def residual(row):
    x,w,a,b,c,g,j=row
    # Common scale for the three quartic identities
    t=522547200
    assert t%(64*1260**2*36//7)==0 and t%(192*6**2*24)==0
    G=g
    J=j*(t//(192*6**2*24))
    ans=(t//15*8*x-t//45*22*(3*w-x)-4*G-4*J,
         t//30*x+t//90*29*(3*w-x)+G-2*J,
         -t//15*2*x-t//90*7*(3*w-x)+G+J)
    return tuple(s-q*(t//160) for s,q in zip(ans,(a,b,c)))
if __name__=='__main__':
    rows=build()
    assert len(rows)==27405
    print(len(rows),'monomials per identity,',sum(any(x) for x in rows),'supported')
    for row in rows:assert residual(row)==(0,0,0)
    print('3 identities PASS')
    hits=0
    for j in range(7):
        row=list(max(rows,key=lambda x:abs(x[j])))
        assert row[j]
        row[j]+=1
        assert any(residual(row))
        hits+=1
    print(hits,'coefficient mutations rejected')
