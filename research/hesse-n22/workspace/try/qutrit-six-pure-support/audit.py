"""Independent spot checks with exact Gaussian integers, plus mutation tests."""
from pathlib import Path
import tempfile, sys, json, gzip
sys.path.insert(0,str(Path(__file__).resolve().parent))
import replay as p

# Gaussian integers as (real, imaginary) pairs. The rays actually have denominator 3.
def mul(z,w):
    a,b=z;c,d=w
    return (a*c-b*d,a*d+b*c)
def conj(z):return z[0],-z[1]
def plus(z,w):return z[0]+w[0],z[1]+w[1]
def sub(z,w):return z[0]-w[0],z[1]-w[1]
def times(z,n):return z[0]*n,z[1]*n
def total(seq):
    z=(0,0)
    for w in seq:z=plus(z,w)
    return z
def dot(x,y):return total(mul(conj(a),b) for a,b in zip(x,y))
def cross(x,y):
    return [conj(sub(mul(x[(i+1)%3],y[(i+2)%3]),mul(x[(i+2)%3],y[(i+1)%3]))) for i in range(3)]
def test(V):
    N=[cross(V[(i+1)%3],V[(i+2)%3]) for i in range(3)]
    H=[dot(V[i],V[j]) for i,j in p.edges]
    assert all(dot(x,x)==(9,0) for x in V)
    for i,j in p.G:
        A=p.atom('nrm',i,j)
        for k,l in p.G:
            result=(0,0)
            for (s,t),pol in A.items():
                for exp,coef in pol.items():
                    z=(int(k==l),0) if s==-1 else mul(V[s][k],conj(V[t][l]))
                    power=int(s!=-1)
                    for a,g in enumerate(H):
                        for _ in range(p.digit(exp,a)):
                            z=mul(z,g);power+=1
                    assert power<=2
                    result=plus(result,times(z,coef*9**(2-power)))
            assert result==mul(N[i][k],conj(N[j][l]))
V=[[(1,0),(0,2),(2,0)],[(1,1),(2,-1),(1,-1)],[(0,-1),(-2,0),(0,2)]]
test(V)
test([V[1],V[0],V[1]])
test([[(3,0),(0,0),(0,0)],[(0,0),(0,3),(0,0)],[(0,0),(0,0),(-3,0)]])
print('All 243 normal-vector outer entries agree over the Gaussian rationals.')
with tempfile.TemporaryDirectory() as t:
    path=Path(t)/'bad.gz'
    for k in ('negative diagonal','invalid scalar','zero target','broken balance','wrong band'):
        with gzip.open('cert1.json.gz','rt') as f:data=json.load(f)
        if k=='negative diagonal':data[6][0][5][0]=-1
        if k=='invalid scalar':data[4][0]=-1
        if k=='zero target':data[3][-1]=0
        if k=='broken balance':data[6]=[b for b in data[6] if b[0]!='T' or b[1]==2]
        if k=='wrong band':data[1]='1.54'
        path.write_bytes(gzip.compress(json.dumps(data).encode(),compresslevel=1))
        try:p.check(path)
        except AssertionError:print('Rejected',k)
        else:raise ArithmeticError(k)

# Compare the off-diagonal polynomial sum including its diagonal restoration
# to a direct 5-by-5 Gram sum on a collection of rational vectors.
from fractions import Fraction as Q
rays=V+[[(1,0),(2,0),(0,2)],[(1,0),(0,-2),(0,-2)]]
rays=[[times(a,Q(1,3)) for a in v] for v in rays]
prices=[Q(i,12) for i in [3,4,7,9,10]]
Z=[(1,0),(0,0),(0,0)]
def sq(z):
    return z[0]**2+z[1]**2
def value(P,i,j):
    q=[rays[i],rays[j],Z]
    e=[dot(q[a],q[b]) for a,b in p.edges]+[(prices[i],0),(prices[j],0)]
    y=(0,0)
    for m,c in P.items():
        z=(c,0)
        for t,k in enumerate(e):
            for _ in range(p.digit(m,t)):z=mul(z,k)
        y=plus(y,z)
    assert y[1]==0
    return y[0]
def functions(i,n):
    x=sq(rays[i][0])
    return [t*x**h for t in (1,prices[i]) for h in range(n)]
def kernels(i,j):
    v,w=rays[i],rays[j]
    g=dot(v[1:],v[1:])[0]*dot(w[1:],w[1:])[0]
    h=dot(v[1:],w[1:])
    a=mul(h,mul(v[0],conj(w[0])))
    m=sq(h)
    return 1,2*m-g,6*m*m-6*m*g+g*g,a[0],(3*m-2*g)*a[0],mul(a,a)[0]
for number in (1,6):
    with gzip.open('cert%d.json.gz'%number,'rt') as f:gram=json.load(f)[7]
    for k,(n,K,C) in enumerate(zip([3,2,1,2,1,1],p.harmonic(gram),gram)):
        full=0
        restored=0
        for i in range(5):
            for j in range(5):
                if i!=j:restored+=value(K,i,j)
                f=functions(i,n)
                h=functions(j,n)
                full+=kernels(i,j)[k]*sum(f[a]*h[b]*C[max(a,b)*(max(a,b)+1)//2+min(a,b)]
                                           for a in range(2*n) for b in range(2*n))
        assert restored==full and full>0
print("12 full Gram sums match the off-diagonal formulas with restoration.")
