"""Positive mixture certificates for arbitrary costs on a fixed contact frame."""
from fractions import Fraction as F
from replay import m, mmul, star, sub, times, load, volume


def plus(a,b):
    return m.mm(lambda i,j:m.add(a[i][j],b[i][j]))


def normal(first,second):
    def minor(i,j):
        return m.bar(m.sub(m.mul(first[i],second[j]),m.mul(first[j],second[i])))
    return [minor(1,2),minor(2,0),minor(0,1)]


def pair_report(tup,strategy):
    rays,P,c,_,_=tup
    pivot,b=strategy['pivot'],strategy['default']
    effects=[m.eye(0) for _ in c]
    for j,coeff in enumerate(strategy['planes']):
        x=m.tr(mmul(P[pivot],P[j]))
        weight=c[j]*(1-x)/2
        if not weight:
            continue
        from deleted import projector
        N=projector(normal(rays[pivot],rays[j]))
        vec=[m.add(m.mul(coeff[0],rays[pivot][k]),m.mul(coeff[1],rays[j][k])) for k in range(3)]
        assigned=projector(vec)
        other=sub(sub(m.eye(1),N),assigned)
        assert m.is_psd(other) and mmul(N,assigned)==m.eye(0)
        for label,proj in ((pivot,assigned),(j,other),(b,N)):
            effects[label]=plus(effects[label],times(proj,weight))
    assert all(m.total(a[k][l] for a in effects)==m.eye(1)[k][l] for k in range(3) for l in range(3))
    return effects


def verify_cover(physical,certificate,tighten=False):
    tup=load(physical)
    _,P,c,_,_=tup
    K=[]
    volume(physical,tup,K)
    assert len(K)==len(c)
    budget=F(1,12)
    w=F(certificate['volume'])
    assert w>=0
    bound=[times(sub(times(sub(m.eye(1),p),budget*ci),k),w) for ci,p,k in zip(c,P,K)]
    marginals=[w*ci for ci in c]
    total=w
    for strategy in certificate['pairs']:
        v=F(strategy['weight'])
        assert v>0
        total+=v
        for i,f in enumerate(pair_report(tup,strategy)):
            q=sub(m.eye(1),P[i])
            marginals[i]+=v*m.tr(f)
            bracket=sub(times(q,budget*m.tr(f)),mmul(mmul(q,f),q))
            bound[i]=plus(bound[i],times(bracket,v))
    assert total==1
    if tighten:
        # Search an integer grid with the same exact PSD test used at replay.
        lo,hi=0,10**9
        while hi-lo>1:
            mid=(hi+lo)//2
            g=F(mid,10**9)
            if all(m.is_psd(sub(L,times(sub(m.eye(1),p),g*ci))) for ci,p,L in zip(c,P,bound)):
                lo=mid
            else:
                hi=mid
        certificate['gamma']=str(F(lo,10**9))
    gamma=F(certificate['gamma'])
    assert gamma>0
    for ci,p,L in zip(c,P,bound):
        assert m.is_psd(sub(L,times(sub(m.eye(1),p),gamma*ci)))
    from replay import roots
    assert min(marginals)>0 and sum(marginals)==3
    radius=roots(F(3))[0]*gamma*min(ci/ti for ci,ti in zip(c,marginals))
    radius=F((radius*10**8).__floor__(),10**8)
    assert radius>0
    print(f'Uniform projector-distance neighborhood radius >= {radius}.')
    print(f'All-cost B1/B2 mixture verified: {len(certificate["pairs"])} conditional strategies; normalized surplus >= {3*gamma}.')
