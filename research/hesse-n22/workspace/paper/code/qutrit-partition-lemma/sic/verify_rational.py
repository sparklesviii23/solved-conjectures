"""Rational two-sided bounds for all four partition rules on one Gaussian-rational frame."""
from fractions import Fraction as F
from itertools import combinations
from math import isqrt

TRIPLES=list(combinations(range(9),3))
PARTS=[(k,j,TRIPLES.index(tuple(sorted(set(range(9))-set(t)-set(u)))))
       for k,t in enumerate(TRIPLES) if 0 in t for j,u in enumerate(TRIPLES)
       if not set(t)&set(u) and min(set(range(9))-set(t)) in u]
I=(1,1,1,0,0,0,0,0,0)
ZERO=(0,)*9

def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def mul(k,a):return tuple(k*x for x in a)
def trace(a):return sum(a[:3])
def pair(a,b):return sum(x*y for x,y in zip(a[:3],b[:3]))+2*sum(x*y for x,y in zip(a[3:],b[3:]))
def determinant(a):
    x,y,z,u,v,s,t,h,k=a
    return x*y*z-x*(h*h+k*k)-y*(s*s+t*t)-z*(u*u+v*v)+2*((u*h-v*k)*s+(u*k+v*h)*t)
def psd(a):
    x,y,z,u,v,s,t,h,k=a
    return min(x,y,z,x*y-u*u-v*v,x*z-s*s-t*t,y*z-h*h-k*k,determinant(a))>=0

def ratios():
    p,q,a,b=1000048,1000047,-1122473827167,1319326550912
    assert a*a+b*b==p**4+p*p*q*q+q**4
    k=F(-12000436,10000000)
    co,si=(1-k*k)/(1+k*k),2*k/(1+k*k)
    u=(a*co-b*si-p*p-q*q)/(p*q)
    v=(a*si+b*co)/(p*q)
    return [(F(p,q),F(0)),(u,v),(u,-v)]

def frame():
    out=[]
    for shift in range(3):
        i,j=(1+shift)%3,(2+shift)%3
        for x,y in ratios():
            d=1+x*x+y*y
            h=[F(0)]*9
            h[i]=1/d;h[j]=1-h[i]
            k=3+2*[(0,1),(0,2),(1,2)].index(tuple(sorted((i,j))))
            h[k]=x/d;h[k+1]=(-y if i<j else y)/d
            out.append(tuple(h))
    assert all(psd(h) and trace(h)==1 and pair(h,h)==1 for h in out)
    assert tuple(map(sum,zip(*out)))==mul(3,I)
    return out

def gaussian_frame(rows):
    assert len(rows)==9
    out=[]
    for row in rows:
        assert len(row)==3 and all(len(z)==2 and all(type(k) is int for k in z) for z in row)
        n=sum(a*a+b*b for a,b in row)
        assert n>0
        h=[F(a*a+b*b,n) for a,b in row]
        for (a,b),(c,d) in combinations(row,2):
            h.extend((F(a*c+b*d,n),F(b*c-a*d,n)))
        out.append(tuple(h))
    assert tuple(map(sum,zip(*out)))==mul(3,I), 'frame is not exactly tight'
    return out

def mass_intervals(dets,mode,rec):
    if mode=='adaptive':
        p=rec['p']
        assert len(p)==280 and min(p)>=0 and sum(p)>0
        weights=[F(x,sum(p)) for x in p]
        error=F(0)
    else:
        grid=10**22
        raw=[]
        for t,u,v in PARTS:
            a=dets[t]*dets[u]*dets[v]
            if mode=='half':
                raw.append(isqrt((a*grid**2).__floor__()))
            else:
                raw.append(int(grid*(a if mode=='one' else a*a)))
        total=sum(raw)
        assert total>0
        weights=[F(x,total) for x in raw]
        # Each unnormalized weight rounds down by less than 1/grid.
        error=F(2*len(PARTS),total)
    m=[F(0)]*84
    for w,part in zip(weights,PARTS):
        for t in part:m[t]+=w
    return m,error

def sqrt_down(x):
    return F(isqrt(int(x*10**32)),10**16)

def check(rec,P,dets,mode,n):
    m,err=mass_intervals(dets,mode,rec)
    def decode(x):
        assert len(x)==9 and all(type(a) is int for a in x)
        return tuple(F(a,n) for a in x)
    W=list(map(decode,rec['W']))
    assert len(W)==9 and all(trace(w)==0 for w in W)
    slope=sum(pair(w,p) for w,p in zip(W,P))
    assert slope>0
    roofs=[]
    assert len(rec['H'])==len(rec['d'])==len(TRIPLES)
    for t,H,d in zip(TRIPLES,rec['H'],rec['d']):
        assert len(d)==3 and all(type(a) is int for a in d)
        H=decode(H);d=[F(x,n) for x in d]
        for i,shift in zip(t,d):
            assert psd(sub(add(H,mul(shift,I)),W[i]))
        roofs.append(trace(H)+sum(d))
    assert len(roofs)==84
    pr=[sum(roofs[t] for t in part) for part in PARTS]
    upper=(max(pr) if mode=='adaptive' else sum(q*h for q,h in zip(m,roofs))+err*max(map(abs,pr)))/slope
    h=F(rec['h'],n)
    lower=F(rec['lower'],100000)
    assert 0<lower<h<1
    a=lower/h
    S=[ZERO]*9
    assert len(rec['Q'])==84
    for k,(t,first) in enumerate(zip(TRIPLES,rec['Q'])):
        assert len(first)==2
        blocks=list(map(decode,first))
        blocks.append(sub(sub(I,blocks[0]),blocks[1]))
        assert all(trace(q)==1 and psd(q) for q in blocks)
        for q,i in zip(blocks,t):
            S[i]=add(S[i],mul(m[k],q))
    residue=F(0)
    for p,s in zip(P[:8],S[:8]):
        delta=sub(add(mul(lower,p),mul((1-lower)/3,I)),add(mul(a,s),mul((1-a)/3,I)))
        # Frobenius norm bounds operator norm. Law error is in l1 on partitions.
        residue+=sqrt_down(pair(delta,delta))+F(1,10**16)+a*err
    c=F(rec.get('edge_floor','1/20'))
    assert c>0
    reach={8}
    for _ in range(8):
        reach|={i for i in range(9) if any(i!=j and sum(m[k] for k,t in enumerate(TRIPLES) if i in t and j in t)-err>=c for j in reach)}
    if mode=='adaptive':
        # A uniform random bijection to three copies of a basis transfers
        # each spectral difference with probability 1/8 by a label swap.
        assert 8*residue < 1-a
    else:
        assert len(reach)==9
        # Every triple contains at most two spanning-tree edges.
        assert 2*residue/c < (1-a)/3, (mode,float(residue),float(1-a))
    ceiling=F(rec['upper'],100000)
    assert lower<ceiling and upper<ceiling
    print(f'  Rational nine-ray frame {mode}: {float(lower):.5f} <= v < {float(ceiling):.5f}')

def verify(data):
    assert type(data['denom']) is int and data['denom']>0
    P=gaussian_frame(data['rays']) if 'rays' in data else frame()
    dets=[determinant(add(add(P[i],P[j]),P[k])) for i,j,k in TRIPLES]
    assert all(0<=x<=1 for x in dets)
    for mode in ('half','one','two','adaptive'):
        check(data[mode],P,dets,mode,data['denom'])
