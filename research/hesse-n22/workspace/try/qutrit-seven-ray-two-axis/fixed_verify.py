"""Standard-library proof of anchored two-axis locks for exact binary input rays and tubes."""
import hashlib
import json
import sys
import zipfile
from fractions import Fraction as F
from pathlib import Path
from dataclasses import dataclass

@dataclass(frozen=True)
class G:
    x:F=F(0)
    y:F=F(0)
    def __add__(a,b):
        if not isinstance(b,G):b=G(b)
        return G(a.x+b.x,a.y+b.y)
    __radd__=__add__
    def __neg__(a):return G(-a.x,-a.y)
    def __sub__(a,b):return a+(-b)
    def __rsub__(a,b):return b+(-a)
    def __mul__(a,b):
        if not isinstance(b,G):return G(a.x*b,a.y*b)
        return G(a.x*b.x-a.y*b.y,a.x*b.y+a.y*b.x)
    __rmul__=__mul__
    def bar(a):return G(a.x,-a.y)
    def n(a):return a.x*a.x+a.y*a.y
def add(A,B):return [[x+y for x,y in zip(a,b)] for a,b in zip(A,B)]
def sc(A,t):return [[x*t for x in a] for a in A]
def sub(A,B):return add(A,sc(B,-1))
def product(A,B):return [[sum(x*y for x,y in zip(a,b)) for b in zip(*B)] for a in A]
def tr(A):
    s=sum(A[i][i] for i in range(3));assert s.y==0
    return s.x
def outer(u):return [[x*y.bar() for y in u] for x in u]
def det(A):
    (a,b,c),(d,e,f),(g,h,i)=A
    return a*(e*i-f*h)+b*(f*g-d*i)+c*(d*h-e*g)
def pd(A):
    assert all(A[i][j]==A[j][i].bar() for i in range(3) for j in range(3))
    return A[0][0].x>0 and A[0][0].x*A[1][1].x>A[0][1].n() and det(A).x>0
I=[[G(i==j) for j in range(3)] for i in range(3)]
ZERO=sc(I,0)
def check(row,mutation):
    R=row['r'];r=[[G(F(x),F(y)) for x,y in zip(a,b)] for a,b in zip(*R)]
    if 'integer_rays' in row:r=[[G(F(x),F(y)) for x,y in a] for a in row['integer_rays']]
    B=[outer(v) for v in r];norm=[tr(A) for A in B];P=[sc(A,1/z) for A,z in zip(B,norm)];Q=[sub(I,H) for H in P]
    w=[F(x) for x in row['weights']];assert all(x>=0 for x in w) and sum(w)>0
    S=ZERO
    for A,x in zip(P,w):S=add(S,sc(A,x/sum(w)))
    # Optional strict admissibility. A strict rational spectral sandwich gives an independent witness.
    m=F(row['conditioning_m'],10**10) if 'conditioning_m' in row else None
    if m is not None:assert pd(sub(S,sc(I,m))) and pd(sub(sc(I,2*m),S))
    effects=[ZERO]*7;mass=sum(b['a'] for b in row['blocks']);grid=row['grid']
    assert grid>0 and mass>0
    radius=F(row['radius_numerator'],row['radius_denominator'])
    if mutation=='radius':radius=F(1)
    assert 0<radius<F(1,2)
    for k,b in enumerate(row['blocks']):
        (i,j,l)=b['labels']; a=F(b['a'],mass); assert len({i,j,l})==3 and a>0
        # A perturbed triple remains nonsingular if 2 |det A|/3 > sqrt(6)*radius.
        d=det([r[i],r[j],r[l]]).n()/(norm[i]*norm[j]*norm[l])
        assert 4*d>54*radius**2
        encoded=b['m'];X=[[G(F(x,grid),F(y,grid)) for x,y in rr] for rr in encoded]
        X=product(product(Q[i],X),Q[i]);X=add(X,sc(Q[i],(1-tr(X))/2))
        if mutation=='plane' and k==0:X=add(X,P[i])
        assert tr(X)==1 and product(P[i],X)==ZERO
        Y=sub(Q[i],X)
        assert pd(add(X,P[i])) and pd(add(Y,P[i]))
        for target,H in ((i,P[i]),(j,X),(l,Y)):effects[target]=add(effects[target],sc(H,a))
    total=ZERO
    for E in effects:total=add(total,E)
    assert total==I
    bound=F(1,12) if mutation!='budget' else F(0)
    for i,E in enumerate(effects):
        e=tr(E)
        if e==0:assert E==ZERO;continue
        L=sub(sc(Q[i],(bound-2*radius)*e),product(product(Q[i],E),Q[i]))
        assert pd(add(L,P[i]))
    print('EXACT repeated labels unnecessary for',row['name'],'; all costs at 3/4, projector radius',radius,'; blocks',len(row['blocks']),';',('exact strictly conditioned witness' if m else 'certificate independent of conditioning'),flush=True)
def main():
    if not __debug__:raise RuntimeError('Assertions required')
    here=Path(sys.argv[0]).resolve()
    if here.suffix=='.pyz':
        with zipfile.ZipFile(here) as z:data=z.read('fixed_records.json')
    else:data=here.with_name('fixed_records.json').read_bytes()
    if sys.argv[1:]==['--mutations']:
        import subprocess
        for mode in ('budget','plane','radius'):
            p=subprocess.run([sys.executable,'-IS',str(here),mode],cwd='/tmp',capture_output=True,text=True)
            assert p.returncode!=0 and 'AssertionError' in p.stderr,mode
            print('REJECTED',mode)
        return
    assert len(sys.argv)<=2
    mode=sys.argv[1] if len(sys.argv)>1 else None
    rows=json.loads(data)
    assert rows
    for row in rows:check(row,mode)
    print('Exact data SHA-256',hashlib.sha256(data).hexdigest())
if __name__=='__main__':main()
