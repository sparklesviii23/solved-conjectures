"""An integer bound on the positive part of the Hesse basis image."""
import sys,json,gzip
from pathlib import Path
src=Path(__file__).resolve().parent
sys.path.insert(0,str(src.parent/'qutrit-hesse-local'))
from verify import A, O, w, matrix, ix, interval, outer, inner, mm, polar_rows, inertia, F, lo, hi
from functools import lru_cache
if not __debug__:raise RuntimeError('Assertions required')
N=10**18
D=10**11
def tr(m):return list(zip(*m))
def dot(x,y):return sum(u*v for u,v in zip(x,y))
def prod(m,n):
    r=tr(n)
    return [[dot(x,y) for y in r] for x in m]
def maxabs(m):return max(max(map(abs,r)) for r in m)
def gramians():
    rows,d=polar_rows()
    s,t=interval(d);assert s>0
    @lru_cache(None)
    def rounded(x,k):
        a,b=interval(x)
        l=min(a/s**2,a/t**2)/k
        h=max(b/s**2,b/t**2)/k
        y=round(N*l)
        assert y-1<=N*l<=N*h<=y+1
        return y
    P=[]
    for j in ix:
        for root in (O,w,w*w):
            x=[O,-root,A(0)]
            P.append(outer(x[j:]+x[:j]))
    B=[]
    for row in rows:
        L={}
        for i,k in row.items():
            a,b=mm(P[i],k),mm(k,P[i])
            L[i]=matrix(lambda u,v:a[u][v]+b[u][v])
        B.append(L)
    K=[];J=[]
    for r,u in zip(rows,B):
        ks=[];js=[]
        for h in rows:
            I=h.keys()&r.keys()
            v=sum((inner(r[a],h[a]) for a in I),A(0)).real()
            z=sum((inner(u[a],h[a]) for a in I),A(0)).real()
            ks.append(rounded(v,1));js.append(rounded(z,2))
        K.append(ks);J.append(js)
    assert K==[list(x) for x in tr(K)] and J==[list(x) for x in tr(J)]
    # At high precision independently check the old singular value bound.
    test=[[K[i][j]-82*(N//100)*(i==j) for j in range(i+1)] for i in range(72)]
    assert inertia(test)==(55,17) and F(82,100)-F(72,N)>F(81,100)
    W=[[int(i==j) for j in range(72)]+[-int(j in row) for j in range(9)]
        for i,row in enumerate(rows)]
    return K,J,W
def input_check(G,K,J,T):
    assert len(T)==72 and all(len(z)==72 and all(type(b)==int for b in z) for z in T)
    assert maxabs(T)<=2*D and max(abs(sum(row)) for row in T)*10**8<=D
    s=sum(dot(a,b) for a,b in zip(prod(T,K),T))+sum(sum(map(abs,a))**2 for a in T)
    assert 0<=s and F(s,N*D**2)<F(1,10**10)
    H=[[8*u-7*v for u,v in zip(a,b)] for a,b in zip(K,J)]
    V=[[72*z-sum(row) for z in row] for row in G]
    C=prod(tr(V),prod(H,V));den=N*(72*D)**2
    r=[sum(map(abs,z)) for z in tr(V)]
    for i in range(72):
        for j in range(72):
            top=2*(C[i][j]+15*r[i]*r[j])-(T[i][j]+T[j][i])*N*(72**2)*D
            assert F(top,2*den)<F(79483,100000)
    assert F(10,9)/10**5+F(1,72*10**8)<F(12,10**6)
    assert F(10,9)/F(81,100)/10**6<F(2,10**6)
    assert F(79483,100000)+F(12,10**6)<F(89155,10**5)**2
    assert (F(89155,10**5)+F(6,10**6))**2<F(795,1000)
    assert (72*F(397,500))**2*F(795,1000)+F(9,4)<51**2
    print("weighted norm squared below 159/200, input radius 1/51")
def run(G,Y):
    for H,m in [(G,72),(Y,81)]:
        assert len(H)==m and all(len(z)==72 and all(type(b)==int for b in z) for z in H)
    assert maxabs(G)<=D and maxabs(Y)<=3*D
    K,J,W=gramians()
    assert maxabs(K)<=2*N
    # In hundredths the desired squared singular value is 81.
    KGK=prod(prod(K,G),K)
    r=max(abs(v-u*N*D) for row,line in zip(KGK,K) for v,u in zip(row,line))
    err=F(r,N*N*D)+F(72**2*5+1,N)
    assert 72*err<F(1,10**6)
    print("operator error for K G K - K below 10^-6")
    # ||Y B||_F^2 = tr(Y K Y^t).
    s=sum(dot(a,b) for a,b in zip(prod(Y,K),Y))+sum(sum(map(abs,a))**2 for a in Y)
    assert 0<=s and F(s,N*D**2)<F(1,10**8)
    print("Frobenius norm of Y B below 10^-4")
    GW=prod(G,W);YW=prod(Y,W)
    C=prod(tr(GW),prod(J,GW))
    norms=[sum(map(abs,row)) for row in tr(GW)]
    for i in range(81):
        for j in range(81):
            v=2*(C[i][j]+norms[i]*norms[j])-(YW[i][j]+YW[j][i])*N*D
            if min(i,j)>=72:v-=145*N*D*D
            assert v*10**5<=2*N*D**2,(i,j)
    print("entrywise upper bound 145/2 on mark block plus 10^-5 everywhere")
    # ||W x|| <= (24 + sqrt(24)) a.  Use the slightly larger integer 29.
    assert F(29,1)/F(9,10)<33
    assert F(33,10**6)/F(81,100)<F(1,20000)
    upper=F(145,2)+F(25**2,10**5)+F(25*33,10**4)
    assert upper<F(853,100)**2 and (F(853,100)+F(1,20000))**2<73
    t=(hi-3)/6
    assert t<F(397,500)
    assert 73*t*t< F(1152,25)
    print("squared off-diagonal constant 73, contact radius 1/15")
    input_check(G,K,J,json.load(gzip.open(src/'primal.gz')))
    print("PASS")
if __name__=="__main__":
    run(*json.load(gzip.open(src/'witness.gz')))
