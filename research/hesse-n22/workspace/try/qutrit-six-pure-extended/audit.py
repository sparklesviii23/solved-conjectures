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
        with gzip.open('cc233.json.gz','rt') as f:data=json.load(f)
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

# Independent contraction of the actual mixed Gram matrices with the data in cc233.
# A_i = c_i c_i^*.  The contractions are additive in A_i.
zero=(0,0)
def scale(a,z):return [mul(x,z) for x in a]
def diff(a,b):return [sub(x,y) for x,y in zip(a,b)]
def project(a,v):return scale(v,dot(v,a))
def H(a):return [zero]+a[1:]
def sqnorm(a):return dot(a,a)[0]
N=range(5)
L=range(3)
X=[sq(v[0]) for v in rays]
eta=[H(project(Z,v)) for v in rays]
with gzip.open('cc233.json.gz','rt') as f:raw=json.load(f)
a=p.alpha
M0=((1-a*(3-4*a))*Q(raw[2])-1)/(a*(1-a))
C=raw[7]
def evalmatrix(A,i,j,c):
    q=[rays[i],rays[j],Z]
    e=[dot(q[a],q[b]) for a,b in p.edges]+[(prices[i],0),(prices[j],0)]
    y=zero
    for (r,t),poly in A.items():
        factor=dot(c,c) if r<0 else mul(dot(c,q[r]),dot(q[t],c))
        for m,d in poly.items():
            z=times(factor,d)
            for h,u in enumerate(e):
                for _ in range(p.digit(m,h)):z=mul(z,u)
            y=plus(y,z)
    assert y[1]==0
    return y[0]
def verify(c):
    assert all(dot(c[i],rays[i])==zero and sqnorm(c[i])>0 for i in N)
    assert 0<sum(prices[i]*sqnorm(c[i]) for i in N)<M0
    w=[H(project(Z,v)) for v in c]
    def gamma(k,i,j):
        z=dot(eta[j],w[i])
        if k==5:z=mul(z,dot(eta[j],eta[i]))
        return z[0]
    targets=iter(p.cost_harmonic(C,Q(raw[2])))
    gram=iter(C)
    checked=0
    for k,n in enumerate([3,2,1,2,1,1]):
        sp=k in (3,5)
        for adj in range(1+int(sp)):
            h=next(gram)
            desc=[(0,[functions(i,n)[l] for i in N]) for l in range(2*n)]
            desc.extend((m,[prices[i]*X[i]**l for i in N]) for m in [1,2] for l in range(min(n,2)))
            if sp:desc.append((3,prices))
            def F(i,t):
                if not sp:return [c[i] if t==1 else project(c[i],Z)]
                out=[]
                for l in (1,2):
                    if t<3:
                        vec=c[i] if t==1 else project(c[i],Z)
                        out.append(scale(vec,eta[i][l] if adj else conj(eta[i][l])))
                    elif adj:
                        out.append(scale(Z,c[i][l]))
                    else:
                        out.append([c[i][0] if j==l else zero for j in L])
                return out
            summed=0
            for b,(t,v) in enumerate(desc):
                for r,(l,y) in enumerate(desc[:b+1]):
                    d=h[b*(b+1)//2+r]*(1 if b==r else 2)
                    tag,A=next(targets)
                    assert tag==(2 if t==0 else 0)
                    poly=sum(evalmatrix(A,i,j,Z if tag==2 else c[i]) for i in N for j in N if i!=j)
                    if l==0:
                        if t==3:direct=sum(v[i]*y[j]*gamma(k,i,j) for i in N for j in N)
                        else:
                            g=[(1,sqnorm(c[i]),sq(c[i][0]))[t] for i in N]
                            direct=sum(v[i]*g[i]*y[j]*kernels(i,j)[k] for i in N for j in N)
                    else:
                        direct=0
                        for i in N:
                            pref=[1,sqnorm(eta[i])][int(k==5)] if sp else kernels(i,i)[k]
                            g=sum(dot(z,q)[0] for z,q in zip(F(i,t),F(i,l)))
                            direct+=M0*v[i]*y[i]*pref*g/prices[i]
                    assert d*direct==poly,(k,adj,t,l,b,r,d*direct,poly)
                    summed+=poly
                    checked+=1
            assert summed>0
    assert next(targets,None) is None and next(gram,None) is None
    print('All',checked,'mixed entries match direct Gram and Cauchy contractions.')
for j in [1,2]:
    c=[diff(rays[(i+j)%5],project(rays[(i+j)%5],rays[i])) for i in N]
    verify(c)
with tempfile.TemporaryDirectory() as t:
    path=Path(t)/'bad.gz'
    for k in ('harmonic diagonal','mixed coefficient','switch model'):
        with gzip.open('cc233.json.gz','rt') as f:data=json.load(f)
        if k=='harmonic diagonal':data[7][-1][-1]=-1
        if k=='mixed coefficient':data[7][0][-2]+=10**17
        if k=='switch model':data[8][0]=0
        path.write_bytes(gzip.compress(json.dumps(data).encode(),compresslevel=1))
        try:p.check(path)
        except AssertionError:print('Rejected',k)
        else:raise ArithmeticError(k)
