"""Check the complete corank-one covers using exact integer/rational arithmetic."""
import gzip
import json
import pathlib
import sys
import zipfile
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
import gram
import extra

if not __debug__:
    raise RuntimeError("Certificates require assertions")
GRID=512
UNIT=10**10
SCALE=10**14

def read_blob(name):
    if zipfile.is_zipfile(sys.argv[0]):
        with zipfile.ZipFile(sys.argv[0]) as z:
            blob=z.read(name)
    else:
        blob=pathlib.Path(__file__).with_name(name).read_bytes()
    return blob

def read_nodes(d):
    blob=read_blob(f"nodes{d}.json.gz")
    return {tuple(map(int,k.split(','))):v for k,v in json.loads(gzip.decompress(blob)).items()}

def certify_mixture(vectors,D,data,d,u):
    """Certify a stochastic mixture of the polar factors of the stored matrices."""
    val,matrices,responses=data
    assert len(matrices)==len(responses)>0
    w=Q(val,10**8)
    target=w-Q(9,100000)
    assert 0<target<w<=1
    masses=[sum(max(0,a) for a in rows[0]) for rows in responses]
    total=sum(masses)
    n=len(vectors)
    F=[[[0]*d for _ in range(d)] for _ in range(n)]
    for V,rows,m in zip(matrices,responses,masses):
        assert len(V)==len(rows)==d and all(len(v)==d for v in V)
        assert sum((sum(v[i]*v[j] for v in V)-(i==j)*UNIT**2)**2 for i in range(d) for j in range(d)) *10**18 < UNIT**4
        for j,row in enumerate(rows):
            assert len(row)==n
            row=[max(0,b) for b in row]
            if not any(row): row[0]=1
            den=total*sum(row)
            assert den>0
            for a,b in enumerate(row):
                if b:
                    weight=m*b*SCALE//den
                    for i in range(d):
                        for k in range(i+1):
                            F[a][i][k]+=weight*V[i][j]*V[k][j]
    for g,mat in zip(vectors,F):
        c=Q(sum(t*t for t in g),D**2)
        # Symmetric row-sum norm of the discrepancy from the floating proposal's polar mixture.
        def diff(i,j):
            return abs(Q(mat[max(i,j)][min(i,j)],SCALE*UNIT**2)-w*Q(g[i]*g[j],D**2)-(i==j)*(1-w)*c/d)
        bound=max(sum(diff(i,j) for j in range(d)) for i in range(d))
        # Polar error <= 3e-9 per projector, dropped weights cost <=2/SCALE per column.
        bound+=3*d*Q(1,10**9)+2*len(matrices)*d*Q(1,SCALE)
        lam=target/w
        # Inverse D_u applied to a Hermitian error enlarges its norm by at most 2/u-1.
        assert c>0
        target=min(target,w*c/(c+d*(2/u-1)*bound))
    return target

def verify_cover(d):
    v,u={3:(Q(82,100),Q(659,1000)),4:(Q(80,100),Q(556,1000))}[d]
    r2=Q(7,100)**2
    assert 4*v*r2 < (1-v)*(1-4*r2)/d
    # sqrt(d-1) <= 7/4 in these dimensions.
    assert (d-1)*(1-v)/d+7*v*r2+4*r2*(v+(1-v)/d)<1-v
    nodes=read_nodes(d)
    @lru_cache(None)
    def certify(key):
        if not any(key):
            return Q(1)
        D=GRID**2+sum(x*x for x in key)
        vectors=[[D*(a==j)-2*key[a]*x if a<d else -2*GRID*x for j,x in enumerate(key)] for a in range(d+1)]
        return certify_mixture(vectors,D,nodes[key],d,u)
    bits=list(product((0,1),repeat=d))
    counts=Counter()
    def visit(pos,side):
        if any(a>b+side for a,b in zip(pos,pos[1:])) or 2*max(pos)*GRID+sum(x*x for x in pos)>GRID**2:
            return
        hi=[x+side for x in pos]
        rlo=Q(sum(x*x for x in pos),GRID**2)
        rhi=Q(sum(x*x for x in hi),GRID**2)
        if rhi<r2:
            counts['local']+=1
            return
        corners=[tuple(sorted(x+side*b for x,b in zip(pos,bit))) for bit in bits]
        if all(k in nodes or not any(k) for k in corners):
            w=min(certify(k) for k in corners)
            if w>v:
                B=v/u
                A=B-v/w
                assert A>=0
                sq=Q(side,GRID)**2
                m=Q(max(hi),GRID)**2
                e=(d-1)*sq/4
                err=(B+A/d)*2*e*(1+rhi)+B*(e*e+sq*(2*rhi+(d-2)*m))
                lower=(1-v/w)*max((1+rlo)**2/2,(1+rlo)**2-4*m)/d
                if lower>err and (1-v/w)*4*rlo/d>B*sq:
                    assert min(certify(k) for k in corners)==w
                    counts['interpolated']+=1
                    return
        assert side%2==0, (d,pos,side)
        h=side//2
        for bit in bits:
            visit(tuple(x+h*b for x,b in zip(pos,bit)),h)
    visit((0,)*d,GRID//2)
    print("Dimension",d,"rank-one outcomes",d+1,"visibility",v,counts,"checked nodes",certify.cache_info().currsize,flush=True)

def verify_anchors():
    data=json.loads(read_blob("anchors.json"))
    assert [(d,len(G)) for d,_,G,_ in data]==[(3,5),(3,6),(4,6)]
    for d,D,G,proposal in data:
        u=Q(659 if d==3 else 556,1000)
        v=Q(794 if d==3 else 783,1000)
        assert all(sum(g[i]*g[j] for g in G)==D*D*(i==j) for i in range(d) for j in range(d))
        dots=[[sum(x*y for x,y in zip(g,h)) for h in G] for g in G]
        assert all(all(row) for row in dots)
        assert extra.determinant([[z*z for z in row] for row in dots])>0
        w=certify_mixture(G,D,proposal,d,u)
        mintrace=min(Q(row[i],D**2) for i,row in enumerate(dots))
        assert mintrace>Q(3,10) and (1-v/w)*mintrace/d>(2/u-1)/1000
        print("Irreducible open ball",d,len(G),"radius 1/1000 at",v)

if __name__=="__main__":
    gram.verify()
    extra.verify()
    verify_anchors()
    for d in (3,4):
        verify_cover(d)
