"""Exact volume-polar and fixed-default, optimized pair replay at v=3/4."""
from fractions import Fraction as F
from itertools import combinations
from math import isqrt
from deleted import m, multiply as mmul, projector, identity_weights

TARGET = F(3,4)
ALPHA = (1-TARGET)/3
GRID = 10**28


def roots(x):
    assert x >= 0
    n = isqrt(x.numerator * GRID**2 // x.denominator)
    return F(n,GRID), F(n+1,GRID)


def times(a,k):
    return m.mm(lambda i,j: m.scale(k,a[i][j]))


def sub(a,b):
    return m.mm(lambda i,j: m.sub(a[i][j],b[i][j]))


def star(a):
    return m.mm(lambda i,j: m.bar(a[j][i]))


def fnorm(a):
    return roots(sum(x*x+y*y for row in a for x,y in row))[1]


def det(a):
    aa=m.adj(a)
    d=m.total(m.mul(a[0][j],aa[j][0]) for j in range(3))
    assert d[1]==0
    return d[0]


def zrange(c):
    assert 0<c<=1
    q=(1+2*F(7577,10000))/3
    a,b=F(72139,100000),-F(55703,10**6)
    base=F(1,10**5)
    if c==1:
        return base,base
    l,h=roots(q/(1-q))
    u,w=roots(1/(2*(1-c)))
    factor=1-(a+b)*c
    return base+factor*max(0,l-w)**2,base+factor*max(0,h-u)**2


def load(data):
    rays=data['rays']
    P=list(map(projector,rays))
    c=identity_weights(P)
    A=[]
    for proj,factor in zip(P,data['factors'],strict=True):
        u=mmul(sub(m.eye(1),proj),m.unpack(factor))
        a=mmul(u,star(u))
        assert m.is_psd(a) and mmul(a,proj)==m.eye(0)
        A.append(a)
    scale=sum(ci*m.tr(a) for ci,a in zip(c,A))/3
    assert scale>0
    A=[times(a,1/scale) for a in A]
    s=list(map(m.tr,A))
    assert min(s)>0 and sum(ci*si for ci,si in zip(c,s))==3
    return rays,P,c,A,s


def volume(data,tup,operator_bounds=None):
    rays,P,c,A,s=tup
    raw2=[sum(x*x+y*y for x,y in r) for r in rays]
    bounds=[]
    for ci,norm2 in zip(c,raw2):
        lo,hi=zrange(ci)
        bounds.append((roots(lo/norm2)[0],roots(hi/norm2)[1]))
    mass=lo_score=hi_score=F(0)
    cap=F(data['operator_cap']) if 'operator_cap' in data else None
    kernel_bounds=[m.eye(0) for _ in c]
    for num,S in enumerate(combinations(range(9),3)):
        raw=m.mm(lambda i,j: rays[S[j]][i])
        gram=mmul(star(raw),raw)
        vol=det(gram)
        for l in S:
            vol*=c[l]/raw2[l]
        assert vol>=0
        mass+=vol
        if vol==0:
            continue
        C=times(m.unpack(data['polar'][num]),F(1,data['polar_scale']))
        mid=m.mm(lambda i,j: m.scale(bounds[S[j]][0],raw[i][j]))
        err=sum((bounds[i][1]-bounds[i][0])*roots(F(raw2[i]))[1] for i in S)
        prod=mmul(star(C),mid)
        H=m.mm(lambda i,j: m.scale(F(1,2),m.add(prod[i][j],m.bar(prod[j][i]))))
        assert m.is_psd(H) and det(H)>0
        h=det(H)/m.tr(H)**2
        defect=fnorm(sub(mmul(star(C),C),m.eye(1)))
        assert defect<1
        residual=err+fnorm(sub(mid,mmul(C,H)))+defect*fnorm(H)
        dist=defect+2*residual/h
        cost=sum(m.quadratic([C[k][j] for k in range(3)],A[i]) for j,i in enumerate(S))
        column_error=dist*(2+defect)
        radius=sum(s[i] for i in S)*column_error
        if cap is not None or operator_bounds is not None:
            for j,i in enumerate(S):
                Q=sub(m.eye(1),P[i])
                col=[C[k][j] for k in range(3)]
                cc=m.mm(lambda k,l: m.mul(col[k],m.bar(col[l])))
                projected=mmul(mmul(Q,cc),Q)
                # Round the scalar radius upward before the finite sum.
                error=F((column_error*GRID).__ceil__(),GRID)
                inc=m.mm(lambda k,l: m.scale(vol,m.add(projected[k][l],m.scale(error,Q[k][l]))))
                kernel_bounds[i]=sub(kernel_bounds[i],times(inc,-1))
        lo_score+=vol*max(0,cost-radius)
        hi_score+=vol*min(sum(s[i] for i in S),cost+radius)
    assert mass==1
    if operator_bounds is not None:
        operator_bounds.extend(kernel_bounds)
    if cap is not None:
        assert 0<cap<ALPHA
        for ci,Pi,K in zip(c,P,kernel_bounds):
            assert m.is_psd(sub(times(sub(m.eye(1),Pi),ci*cap),K))
        print(f'All nine conditional leakage operators on these rays are bounded by {cap}.')
    return F(1,4)-hi_score,F(1,4)-lo_score


def pairs(tup):
    _,P,c,A,s=tup
    rows=[]
    for i,Pi in enumerate(P):
        low=high=ALPHA*s[i]
        for j,Pj in enumerate(P):
            x=m.tr(mmul(Pi,Pj))
            a,b=m.tr(mmul(A[i],Pj)),m.tr(mmul(A[j],Pi))
            l,h=roots((1-x)*(a+b)**2+x*(a-b)**2)
            offset=ALPHA*(1-x)*s[j]-(a+b)/2
            low+=c[j]/2*(offset+l/2)
            high+=c[j]/2*(offset+h/2)
        bonus=max(m.tr(mmul(a,Pi))/2-(F(1,2)-ALPHA)*si for a,si in zip(A,s))
        rows.append((low+bonus,high+bonus))
    return max(x for x,y in rows),max(y for x,y in rows)


def decimal_interval(lo,hi,places=8):
    k=10**places
    l,h=(lo*k).__floor__(),(hi*k).__ceil__()
    return l,h,k


def run(data):
    tup=load(data)
    ans={}
    for name,interval in [('B1',volume(data,tup)),('B2',pairs(tup))]:
        l,h,k=decimal_interval(*interval)
        assert [l,h,k]==data['expected'][name], (name,l,h,k)
        print(f'{name} exact surplus enclosed by [{l}/{k}, {h}/{k}]')
        ans[name]=interval
    return tup,ans
