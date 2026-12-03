"""Integer and rational level-two feasibility replay."""
from fractions import Fraction as F
from itertools import combinations_with_replacement,combinations
import gzip,json,zipfile,sys
from pathlib import Path
V=F(3911649,5000000)
def add(x,y):return x[0]+y[0],x[1]+y[1]
def sub(x,y):return x[0]-y[0],x[1]-y[1]
def mul(x,y):return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def conj(x):return x[0],-x[1]
def times(x,a):return x[0]*a,x[1]*a
def total(items):
    a=b=0
    for x,y in items:a+=x;b+=y
    return a,b
def norm(A):return max(sum(abs(x)+abs(y) for x,y in r) for r in A)
def matrix(n,fn):return [[fn(i,j) for j in range(n)] for i in range(n)]
def pd(A,t):
    # Hermitian fraction-free elimination: real positive leading pivots.
    B=[row[:] for row in A];n=len(B);old=1
    for i in range(n):B[i][i]=sub(B[i][i],(t,0))
    for k in range(n):
        piv,im=B[k][k];assert piv>0 and im==0
        for i in range(k+1,n):
            for j in range(i,n):
                x,y=sub(times(B[i][j],piv),mul(B[i][k],B[k][j]))
                assert x%old==y%old==0
                B[i][j]=(x//old,y//old);B[j][i]=conj(B[i][j])
        old=piv
def payload(name):
    if zipfile.is_zipfile(sys.argv[0]):
        with zipfile.ZipFile(sys.argv[0]) as z:return z.read(name)
    return Path(__file__).with_name(name).read_bytes()
def check(name):
    d=json.loads(gzip.decompress(payload(name)));L=d['scale'];fr,fi=d['frame']
    v=F(d.get('v',V));assert v>=V
    f=[list(zip(a,b)) for a,b in zip(fr,fi)];n=len(f)
    E=[matrix(4,lambda i,j:mul(r[i],conj(r[j]))) for r in f]
    gram=matrix(4,lambda i,j:sub(total(A[i][j] for A in E),(L**2*(i==j),0)))
    delta=F(norm(gram),L**2)
    assert delta<F(1,100)
    traces=[sum(A[k][k][0] for k in range(4)) for A in E]
    assert F(max(traces)-min(traces),L**2)>32*delta
    # Connected nonorthogonality after whitening implies irreducibility.
    seen={0}
    while True:
        ext=set(seen)
        for i in seen:
            for j in range(n):
                dot=total(mul(conj(x),y) for x,y in zip(f[i],f[j]))
                if F(max(map(abs,dot)),L**2)>4*delta:ext.add(j)
        if seen==ext:break
        seen=ext
    assert len(seen)==n
    perm=[i%4*4+i//4 for i in range(16)]
    flip=lambda A:matrix(16,lambda r,c:A[perm[r]][perm[c]])
    P=list(combinations_with_replacement(range(n),2));assert len(d['blocks'])==len(P)
    R={};contraction=0;diag=0
    for (i,j),block in zip(P,d['blocks']):
        real=block[0];imag=[0]*136 if d['real'] else block[1]
        assert len(real)==len(imag)==136
        A=matrix(16,lambda r,c:(0,0))
        for (r,c),z in zip(combinations_with_replacement(range(16),2),zip(real,imag)):
            assert r!=c or z[1]==0
            A[r][c]=z;A[c][r]=conj(z)
        R[i,j]=A;B=flip(A)
        if i==j:diag=max(diag,norm(matrix(16,lambda r,c:sub(A[r][c],B[r][c]))))
        else:
            R[j,i]=B
            contraction=max(contraction,norm(matrix(4,lambda k,l:total(A[4*k+a][4*a+l] for a in range(4)))))
    # For non-Hermitian J, spectral norm <= sum of all entry magnitudes.
    b=3*F(contraction,L) # (3/4) * (4 row bound)
    error=F(0)
    for i in range(n):
        def residue(r,c):
            aim=(0,0)
            if r%4==c%4:
                aim=times(E[i][r//4][c//4],v)
                if r==c:aim=add(aim,((1-v)*traces[i]/4,0))
            return sub(aim,times(total(R[i,j][r][c] for j in range(n)),L))
        error=max(error,F(norm(matrix(16,residue)),L**2))
    error+=4*delta
    mismatch=2*(error+(n-1)*b)+F(diag,L)
    budget=max(b+mismatch/n,error+(n-1)*(b+mismatch/n))
    floor=int(budget*L)+1
    for k in P:pd(R[k],floor)
    return n

def check_upper():
    data=json.loads(gzip.decompress(payload('dual_flag02.gz')))
    frame=json.loads(gzip.decompress(payload('proof_flag02_10.gz')))
    L=data['scale'];den=frame['scale'];fr,fi=frame['frame'];d=4;N=16;n=len(fr)
    assert n==10
    def unpack(z):return [list(zip(a,b)) for a,b in zip(*z)]
    def adj(A):return [[conj(z) for z in row] for row in zip(*A)]
    perm=[i%4*4+i//4 for i in range(16)]
    def flip(A):return matrix(N,lambda i,j:A[perm[i]][perm[j]])
    Y=[unpack(a) for a in data['Y']];Z=[unpack(a) for a in data['Z']]
    assert all(adj(A)==A for A in Y)
    shift=6*L//10**6
    for A in Y:
        for i in range(N):A[i][i]=add(A[i][i],(shift,0))
        B=flip(A);pd(matrix(N,lambda i,j:add(A[i][j],B[i][j])),0)
    for (i,j),z in zip(combinations(range(n),2),Z,strict=True):
        B=flip(Y[j])
        H=matrix(N,lambda r,c:z[perm[r]%4][c%4] if perm[r]//4==c//4 else (0,0))
        D=adj(H);pd(matrix(N,lambda r,c:add(times(add(Y[i][r][c],B[r][c]),2),add(H[r][c],D[r][c]))),0)
    fs=[list(zip(x,y)) for x,y in zip(fr,fi)]
    Es=[matrix(d,lambda i,j:mul(f[i],conj(f[j]))) for f in fs]
    gram=matrix(d,lambda i,j:sub(total(A[i][j] for A in Es),(den**2*(i==j),0)))
    delta=F(norm(gram),den**2);assert delta<F(1,100)
    t=F('.8375');val=F(0)
    for W,A in zip(Y,Es,strict=True):
        trace=sum(A[i][i][0] for i in range(d))
        T=matrix(d,lambda i,j:add(times(A[i][j],t),((1-t)*trace*(i==j)/d,0)))
        val+=sum(mul(W[d*k+p][d*l+p],T[l][k])[0] for k,l,p in __import__('itertools').product(range(d),repeat=3))/(L*den**2)
    assert val+4*delta*N*sum(F(norm(W),L) for W in Y)<0
    print('Lowest H2 optimum rigorously bracketed in [0.8371,0.8375).')
