"""Rational check of all three Bernstein control matrices on every interval."""
import itertools,json,sys,runpy
from pathlib import Path
from fractions import Fraction as F
base=Path(__file__).resolve().parent
cert=json.loads((base/'certificate.json').read_text())
orientation=runpy.run_path(str(base/'families.py'))['orientation']
def trans(A):return list(map(list,zip(*A)))
def mul(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in trans(B)] for row in A]
def scale(A,s):return [[x*s for x in row] for row in A]
def add(A,B):return [[x+y for x,y in zip(a,b)] for a,b in zip(A,B)]
def sub(A,B):return add(A,scale(B,-1))
def eye(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def norm(A):return sum(abs(x) for row in A for x in row)
def real(A):
    a=[[F(z[0]) for z in row] for row in A];b=[[F(z[1]) for z in row] for row in A]
    return [x+[-z for z in y] for x,y in zip(a,b)]+[y+x for x,y in zip(a,b)]
def vec(v):return real([[z] for z in v])
def proj(V):
    G=mul(trans(V),V)
    assert G[0][0]>0 and G==scale(eye(2),G[0][0])
    return scale(mul(V,trans(V)),1/G[0][0])
def positive(A):
    assert A==trans(A)
    while A:
        assert A[0][0]>0
        A=[[A[i][j]-A[i][0]*A[0][j]/A[0][0] for j in range(1,len(A))] for i in range(1,len(A))]
def det(A):
    if not A:return 1
    return sum((-1)**j*x*det([row[:j]+row[j+1:] for row in A[1:]]) for j,x in enumerate(A[0]) if x)
def round_up(A):
    den=10**14
    return add([[F(int(x*den),den) for x in row] for row in A],scale(I,F(6,den)))

I=eye(6);r=orientation(cert['index']);Q=[sub(I,proj(vec(v))) for v in r]
assert all(mul(trans(vec(v)),vec(v))==scale(eye(2),3) for v in r)
for quartet in (Q[:4],Q[4:]):
    total=scale(I,0)
    for q in quartet:total=add(total,sub(I,q))
    assert total==scale(I,F(4,3))
trip=list(itertools.combinations(range(8),3))
def check(block):
    lo,hi=block['lo'],block['hi']
    bound=F(block['bound'],100000)
    if 'mutate' in sys.argv:bound=F(1,1000)
    assert 0<bound<F(1,12)
    def weights(x):return [F(3*x,384)]*4+[F(3*(96-x),384)]*4
    left,right=weights(lo),weights(hi)
    M=[[scale(I,0) for i in r] for p in range(3)]
    def include(label,op):
        b,d=[i for i in t if i!=label]
        products=[left[b]*left[d],(left[b]*right[d]+right[b]*left[d])/2,right[b]*right[d]]
        for layer,product in zip(M,products):
            layer[label]=round_up(add(layer[label],scale(op,weight*product)))
    assert len(trip)==len(block['rows'])
    for t,choices in zip(trip,block['rows']):
        X=real(trans([r[i] for i in t]));D=det(X)/27
        assert D>=0 and choices
        total=sum(F(w) for _,w,_ in choices)
        for k,w,v in choices:
            assert w>0
            weight=D*F(w)/total
            if k==48:
                U=real(v);delta=norm(sub(mul(trans(U),U),I))
                H0=mul(trans(U),X);H=scale(add(H0,trans(H0)),F(1,2))
                h=F(1,10**6);positive(sub(H,scale(I,h)));assert delta<1
                # V=polar(U) has Frobenius distance <= delta from U.
                # Polar optimality gives ||polar(X)-V||_F <= 2||X-VH||_F/h.
                err=delta+2*(norm(sub(X,mul(U,H)))+delta*norm(H))/h
                for j,label in enumerate(t):
                    V=[[row[j],row[j+3]] for row in U]
                    op=add(mul(V,trans(V)),scale(I,err*(2+err)))
                    include(label,op)
            else:
                assert 0<=k<48
                a,b,d=[t[(k//16+j)%3] for j in range(3)]
                B=proj(mul(Q[a],vec(v)))
                include(b,B)
                include(d,sub(Q[a],B))
    for layer in M:
        for i in range(8):positive(sub(scale(I,bound),mul(Q[i],mul(layer[i],Q[i]))))
    print('exact',lo,hi,bound)
blocks=cert['intervals']
assert blocks[0]['lo']==32 and blocks[-1]['hi']==64
assert all(x['hi']==y['lo'] for x,y in zip(blocks,blocks[1:]))
for b in blocks:
    assert b['lo']<b['hi']
    check(b)
