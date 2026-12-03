from fractions import Fraction as F

def verify_band(data):
    lo,hi=map(F,data[:2]);lam,mu,cb,co=[F(v,10**8) for v in data[2]]
    assert cb<=0 and co<=0 and 0<lo<=hi
    v=F(3,4);B=F(13738,100000);C=F(18198,1000000)
    def interval(p,q,default,depth):
        low=max(lo,(1-v)/(v*(2-3*p)))
        high=min(hi if default else 10*hi,(1+2*v)/(1-v+3*v*p))
        if p:high=min(high,lo+(1-lo)/p)
        if high<low:return 0
        for s in [low,high]:
            x=max(p,min(q,(lam*s+mu)/(2*s)))
            if x*x*s-lam*x*s-mu*x-(cb if default else co)<0:
                assert depth<30,('cell',lo,hi,p,q,s,default)
                mid=(q+p)/2
                return interval(p,mid,default,depth+1)+interval(mid,q,default,depth+1)
        return 1
    count=sum(interval(F(0),F(1,3),d,0) for d in (0,1))
    S=lam+mu+cb+8*co
    margin=(2*(1-v)-v*hi)/3-B-C+3*B*S
    assert margin>0,('margin',margin)
    print('Distinguished-label collision moment at 3/4',lo,hi,'margin',margin,'cells',count)
    return v,lo,hi
