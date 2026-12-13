"""Integer proof for the additional atlas entries. See the accompanying discussion."""
import sys,csv
from pathlib import Path
folder=Path(__file__).resolve().parent
sys.path.insert(0,str(folder.parent/'qutrit-six-label-corpus'))
from verify import *
from audit import lift
from fractions import Fraction
def inner(x,y):
    return sum(a*c+b*d for (a,b),(c,d)in zip(x,y)),sum(a*d-b*c for (a,b),(c,d)in zip(x,y))
def geodesic(R,S):
    assert len(R)==len(S)==9
    for q,p in zip(R,S):
        k=inner(q,q)[0]*inner(p,p)[0]
        assert k>0 and 0<=(k-abs2(inner(p,q)))*10**28<=k
def metadata():
    with ZipFile(src)as f:
        ids=[t[0].decode('utf-32le').strip('\x00')for t in read(f,'frame_id','<U7',(755,),'<28s')]
    with gzip.open(src.parent/'checkrows.csv.gz','rt')as f:
        rows=list(csv.DictReader(f))
    assert len(rows)==len(set(s["frame_id"]for s in rows))==10515
    meta={s["frame_id"]:s for s in rows}
    assert len(set(ids))==755
    for i,r in zip(ids,rays(src)):
        assert int(meta.pop(i)['n'])==len(r)
    return meta
def close(x,y):
    p,q=x.as_integer_ratio()
    a,b=Fraction(y).as_integer_ratio()
    assert abs(p*b-a*q)*10**8<q*b
def shape(R,s):
    n=len(R);assert int(s["n"])==n
    h=[inner(x,x)[0]for x in R]
    g={(i,j):inner(R[i],R[j])for i,j in combinations(range(n),2)}
    pair={ij:abs2(y)for ij,y in g.items()}
    w=Fraction(0)
    for (i,j),k in pair.items():
        t=h[i]*h[j]
        if k*w.denominator>w.numerator*t:w=Fraction(k,t)
    close(w,s['x_max'])
    w=Fraction(0)
    for i,j,k in combinations(range(n),3):
        t=h[i]*h[j]*h[k]
        det=t-h[i]*pair[j,k]-h[j]*pair[i,k]-h[k]*pair[i,j]+2*dot(mul(g[i,j],g[j,k]),g[i,k])
        if det*w.denominator>w.numerator*t:w=Fraction(det,t)
    close(w,s['triple_det_max'])
def atlas():
    p=folder/'directions.bin.gz'
    assert sha256(p.read_bytes()).hexdigest()=="f8998cdeee7f102507293edff275c8655a8a821b64d79f456039f42206c668c1"
    m=metadata()
    with gzip.open(p,"rb")as f:
        for i in range(9760):
            s,n=struct.unpack('<12sB',f.read(13))
            key=s.rstrip(b'\x00').decode('ascii')
            d=m.pop(key)
            assert int(d['n'])==n
            R=list(map(integer,struct.iter_unpack('<6d',f.read(48*n))))
            assert len(R)==n
            yield key,R,d
        assert not f.read(1) and not m
def run():
    radii=[];count=Counter();N=0;weaks=[];n2=n3=0
    H=rays(src)[0];hesse(H)
    with gzip.open(folder/"field.jsonl.gz","rt")as f:
        for j,(key,V,d)in enumerate(atlas()):
            ix,g,B,T=json.loads(next(f))
            assert j==ix
            count[len(V)]+=1
            shape(V,d)
            if not g:
                geodesic(V,H);weaks.append(key)
                continue
            assert len(g)==6 and sorted(set(g))==g and 0<=g[0]<=g[-1]<len(V)
            F=collect(6,B,T)
            r=min(radius(V[i],M)for i,M in zip(g,F))
            assert r>=949212
            for i,M in zip(g,F):
                assert tr(M)>0
                lift(V[i],M,r)
                N+=1
            radii.append((r,key))
            n2+=len(B);n3+=len(T)
        assert not f.read(1)
    assert 3*(949212*10**4+2)*350<10**14
    assert weaks==['G1-00','G2-00','G3-00','G4-00']
    print("additional sizes",sorted(count.items()),"plus earlier 755, union 10515")
    print("matched x_max and triple_det_max within 10^-8 for",sum(count.values()))
    print("Hesse tube",weaks)
    print("strict",len(radii),"binary",n2,"ternary",n3,"ambient",N)
    print("radius denominator",D,"min",min(radii),"median",sorted(radii)[len(radii)//2])
    for r in (949212,10**6,10**7,10**8,5*10**8,10**9):
        print("radius >=",r,"count",sum(x>=r for x,i in radii))
    print("PASS")
if __name__=="__main__":run()
