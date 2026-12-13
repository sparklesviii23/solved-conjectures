"""Second exact replay. Clip polygons, then certify integer null vectors by exterior algebra."""
from fractions import Fraction as F
import sys,math,json,gzip,functools
assert __debug__
def cut(poly,fn):
    out=[]
    for a,b in zip(poly,poly[1:]+poly[:1]):
        A,B=fn(*a),fn(*b)
        if A<=0:out.append(a)
        if A*B<0:out.append(tuple((A*y-B*x)/(A-B) for x,y in zip(a,b)))
    return out
def corners(knots,mode):
    o=F(0);u=F(1)
    poly=[(o,o),(u,o),(u,u),(o,u)] if mode=='end' else [(o,o),(F(1,2),F(1,2)),(o,u)]
    parts=[poly]
    for f in (0,1):
        for a,b in zip(knots,knots[1:]):
            if mode=='end':
                line=(lambda x,y:y-a*b*x) if f==0 else (lambda x,y:1-y-a*b)
            else:
                line=lambda x,y:(x,y)[f]-a*b
            out=[]
            for piece in parts:
                s=[line(*v) for v in piece]
                if min(s)<0<max(s):
                    out.extend([cut(piece,line),cut(piece,lambda x,y:-line(x,y))])
                else:out.append(piece)
            parts=out
    return sorted(set(v for p in parts for v in p))
def floorroot(a):
    t=10**14
    assert a>=0
    return F(math.isqrt(int(a*t*t)),t)
from pathlib import Path
folder=Path(__file__).parent.resolve()
with gzip.open(folder.parent/"qutrit-circular-jung"/"coupling.json.gz","rt")as fp:
    levels=[(F(t,d),F(k,d))for (m,d,t,k),tree in json.load(fp)]
def coh(n,p):
    x,y,z=p
    if n==0:return F(0)
    if n==1:return floorroot(x*y)
    if n==3:return floorroot(F(3,4))
    assert n==2
    s=(1-x)*(1-y)
    k=max([F(0)]+[f for t,f in levels if s>=t*t*(1-z)])
    return max(floorroot(s),floorroot(3*(1-z)/4),k*floorroot(1-z))
@functools.lru_cache(None)
def decode(rec):
    a,b,d,*v=rec
    assert len(v)==6 and all(type(t)==int for t in rec)
    assert a>=0 and b>=0 and a+b<=3 and d>0
    G,H=v[:3],v[3:]
    assert sum(G)==a*d and sum(H)==b*d and min(v)>=0
    assert all(x+y<=d for x,y in zip(G,H))
    if (a,b)==(1,1):
        x,y,z=[j*k for j,k in zip(G,H)]
        assert (z-x-y)**2<=4*x*y
    p,q=[F(x,d) for x in G],[F(x,d) for x in H]
    return (F(1),*p,*q,coh(a,p),coh(b,q[::-1]))
def kernel(C):
    n=len(C)
    minors={0:1}
    for R in zip(*C):
        common=math.lcm(*(x.denominator for x in R))
        nz=[(1<<j,int(x*common)) for j,x in enumerate(R) if x]
        other={}
        for J,h in minors.items():
            for e,c in nz:
                if J&e:continue
                k=-1 if (J&(e-1)).bit_count()%2 else 1
                other[J+e]=other.get(J+e,0)+k*c*h
        if any(other.values()):minors=other
        if next(iter(minors)).bit_count()==n-1:break
    z=[(-1)**j*minors.get((1<<n)-1-(1<<j),0) for j in range(n)]
    if z[-1]<0:z=[-x for x in z]
    assert z[-1]>0 and min(z)>=0
    assert all(sum(x*t for x,t in zip(R,z))==0 for R in zip(*C))
    return z
def audit(data):
    q=[F(x,10000) for x in data["roots"]]
    assert q==sorted(set(q)) and len(q)>1 and q[0]>0
    def env(x,y):
        v=min((x*t*t+y)/(2*t) for t in q)
        assert v*v>=x*y
        return v
    for mode in ('mid','end'):
        pts=corners(q,mode)
        assert pts and len(pts)==len(data[mode])
        vals=[]
        for (x,y),rows in zip(pts,data[mode]):
            b,t,u,d=(F(1),x,y,F(1)) if mode=='mid' else (x,y,1-y,F(1))
            L=(1,b,t,0,0,u,d,env(b,t),env(d,u))
            R=(1,*([(b+t)/3]*3),*([(u+d)/3]*3),0,0)
            C=[]
            for row in rows:
                if isinstance(row,list):C.append(decode(tuple(row)))
                elif row==-1:C.append(tuple(i-j for i,j in zip(R,L)))
                else:
                    assert row in {-2,-3}
                    C.append((0,0,0,0,0,0,0,-int(row==-3),-int(row==-2)))
            assert rows.count(-1)==1 and len(rows)<=9
            z=kernel(C+[tuple(-w for w in R)])
            v=F(z[rows.index(-1)],z[-1])
            assert F('0.797')<=v<=1
            vals.append(v)
        print(mode,len(pts),'floor at 1e-10',int(min(vals)*10**10),flush=True)
    print('PASS clipping and integer kernel audit')
if __name__=="__main__":
    with gzip.open(sys.argv[1] if len(sys.argv)>1 else folder/'path.json.gz','rt') as fp:audit(json.load(fp))
