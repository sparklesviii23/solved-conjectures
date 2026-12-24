# G2 horospherical 7-fold X = closure of G2.[v1+v2] in P(V7 + V14) = P^20.
# Checks: dim X, secant defect (Terracini), quadrics through X, conic through 2 general points.
# Run: python3 -I g2horo.py
import random
from fractions import Fraction as Fr

P = 2147483647
random.seed(12345)

# ---------- exact construction of g2 inside gl7 ----------
# basis order: e1,e2,e3,e0,e-1,e-2,e-3
W = [(1,0,0),(0,1,0),(0,0,1),(0,0,0),(-1,0,0),(0,-1,0),(0,0,-1)]
def wkey(w):  # weight modulo (1,1,1)
    return (w[0]-w[2], w[1]-w[2])
phi = {}
def addform(i,j,k,c):
    import itertools
    idx=[i,j,k]
    for perm in itertools.permutations(range(3)):
        sgn=1
        p=list(perm)
        for a in range(3):
            for b in range(a+1,3):
                if p[a]>p[b]: sgn=-sgn
        t=(idx[p[0]],idx[p[1]],idx[p[2]])
        phi[t]=phi.get(t,0)+sgn*c
addform(0,1,2,1); addform(4,5,6,1)
for i in range(3): addform(3,i,4+i,1)
def ph(i,j,k): return phi.get((i,j,k),0)

def nullspace_fr(rows, n):
    # rows: list of dict col->Fraction ; returns basis of nullspace (list of lists)
    M=[[Fr(r.get(c,0)) for c in range(n)] for r in rows]
    piv=[]; r=0
    for c in range(n):
        pr=None
        for i in range(r,len(M)):
            if M[i][c]!=0: pr=i;break
        if pr is None: continue
        M[r],M[pr]=M[pr],M[r]
        inv=1/M[r][c]
        M[r]=[x*inv for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]!=0:
                f=M[i][c]; M[i]=[a-f*b for a,b in zip(M[i],M[r])]
        piv.append(c); r+=1
        if r==len(M): break
    free=[c for c in range(n) if c not in piv]
    basis=[]
    for f in free:
        v=[Fr(0)]*n; v[f]=Fr(1)
        for i,c in enumerate(piv): v[c]=-M[i][f]
        basis.append(v)
    return basis

# unknowns A[m][i] -> index m*7+i ; equations for i<j<k
import itertools
rows=[]
for (i,j,k) in itertools.combinations(range(7),3):
    r={}
    for m in range(7):
        for (col,val) in ((m*7+i,ph(m,j,k)),(m*7+j,ph(i,m,k)),(m*7+k,ph(i,j,m))):
            if val: r[col]=r.get(col,0)+val
    rows.append(r)
ns=nullspace_fr(rows,49)
print("dim stabilizer algebra =",len(ns))
# weight decomposition: solve per weight class
classes={}
for m in range(7):
    for i in range(7):
        w=tuple(W[m][a]-W[i][a] for a in range(3))
        classes.setdefault(wkey(w),[]).append(m*7+i)
g2=[]  # list of (weightkey, matrix as list 49 Fractions)
for key,cols in classes.items():
    sub=[]
    for r in rows:
        rr={c:v for c,v in r.items() if c in cols}
        if rr: sub.append(rr)
    # nullspace restricted to cols
    loc={c:t for t,c in enumerate(cols)}
    subr=[{loc[c]:v for c,v in rr.items()} for rr in sub]
    b=nullspace_fr(subr,len(cols)) if subr else [[Fr(int(t==s)) for t in range(len(cols))] for s in range(len(cols))]
    for v in b:
        full=[Fr(0)]*49
        for t,c in enumerate(cols): full[c]=v[t]
        g2.append((key,full))
print("weight classes in g2:",sorted([k for k,_ in g2]))
ell=(3,1,-4)
def lval(key):  # key=(w1-w3,w2-w3) ; weight w=(a,b,0) mod (1,1,1); ell has sum 0
    return key[0]*ell[0]+key[1]*ell[1]
roots=[(k,M) for k,M in g2 if k!=(0,0)]
pos=[(k,M) for k,M in roots if lval(k)>0]
neg=[(k,M) for k,M in roots if lval(k)<0]
theta=max(pos,key=lambda t:lval(t[0]))
print("positive roots ell:",sorted(lval(k) for k,_ in pos)," theta ell",lval(theta[0]))
# highest weight of V7
hw=max(range(7),key=lambda i:lval(wkey(W[i])))
print("highest weight vector of V7: basis index",hw, "ell", lval(wkey(W[hw])))

# ---------- mod P linear algebra ----------
def matmul(A,B):
    n=len(A); m=len(B[0]); k=len(B)
    return [[sum(A[i][t]*B[t][j] for t in range(k))%P for j in range(m)] for i in range(n)]
def tomat(v):  # 49 list -> 7x7 mod P
    return [[(v[m*7+i].numerator*pow(v[m*7+i].denominator,P-2,P))%P for i in range(7)] for m in range(7)]
G2M=[tomat(M) for _,M in g2]
def rank_mod(vecs):
    M=[list(v) for v in vecs]
    r=0; ncol=len(M[0]) if M else 0
    for c in range(ncol):
        pr=None
        for i in range(r,len(M)):
            if M[i][c]%P: pr=i;break
        if pr is None: continue
        M[r],M[pr]=M[pr],M[r]
        inv=pow(M[r][c],P-2,P)
        M[r]=[(x*inv)%P for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]%P:
                f=M[i][c]; M[i]=[(a-f*b)%P for a,b in zip(M[i],M[r])]
        r+=1
    return r
def nullspace_mod(rowsM, n):
    M=[list(v) for v in rowsM]; piv=[]; r=0
    for c in range(n):
        pr=None
        for i in range(r,len(M)):
            if M[i][c]%P: pr=i;break
        if pr is None: continue
        M[r],M[pr]=M[pr],M[r]
        inv=pow(M[r][c],P-2,P); M[r]=[(x*inv)%P for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]%P:
                f=M[i][c]; M[i]=[(a-f*b)%P for a,b in zip(M[i],M[r])]
        piv.append(c); r+=1
    free=[c for c in range(n) if c not in piv]
    out=[]
    for f in free:
        v=[0]*n; v[f]=1
        for i,c in enumerate(piv): v[c]=(-M[i][f])%P
        out.append(v)
    return out
# coordinates on g2: choose 14 matrix entries that are pivots
flat=[[m[a][b] for a in range(7) for b in range(7)] for m in G2M]
# pick pivot columns greedily
cols=[]
for c in range(49):
    if rank_mod([[f[cc] for cc in cols+[c]] for f in flat])>len(cols): cols.append(c)
    if len(cols)==14: break
print("g2 coordinate entries:",cols)
def vecW(x,M):  # x: 7-vector, M: 7x7 in g2
    return [xi%P for xi in x]+[M[c//7][c%7]%P for c in cols]
def act(A,x,M):
    Ax=[sum(A[i][j]*x[j] for j in range(7))%P for i in range(7)]
    AM=matmul(A,M); MA=matmul(M,A)
    return Ax,[[ (AM[i][j]-MA[i][j])%P for j in range(7)] for i in range(7)]
def expnil(N):
    I=[[int(i==j) for j in range(7)] for i in range(7)]
    S=[r[:] for r in I]; T=[r[:] for r in I]
    fact=1
    for k in range(1,8):
        T=matmul(T,N); fact=fact*k
        inv=pow(fact,P-2,P)
        S=[[ (S[i][j]+T[i][j]*inv)%P for j in range(7)] for i in range(7)]
    return S
v1=[int(i==hw) for i in range(7)]
v2=tomat(theta[1])
NEG=[tomat(M) for _,M in neg]
def point():
    c=[random.randrange(P) for _ in NEG]; s=random.randrange(1,P)
    N=[[sum(ci*Mi[a][b] for ci,Mi in zip(c,NEG))%P for b in range(7)] for a in range(7)]
    E=expnil(N); Ei=expnil([[(-x)%P for x in r] for r in N])
    x=[sum(E[i][j]*v1[j]*s for j in range(7))%P for i in range(7)]
    M=matmul(matmul(E,v2),Ei)
    return x,M
def tangent(x,M):
    vs=[vecW(x,M)]
    for A in G2M:
        ax,aM=act(A,x,M); vs.append(vecW(ax,aM))
    return vs
pts=[point() for _ in range(3)]
TP=tangent(*pts[0]); TQ=tangent(*pts[1])
print("affine tangent rank (dim X +1):",rank_mod(TP))
print("Terracini rank (dim SX +1):",rank_mod(TP+TQ))
import json
json.dump({"P":P},open("/dev/null","w"))
# quadrics vanishing on X
mons=[(i,j) for i in range(21) for j in range(i,21)]
samp=[vecW(*point()) for _ in range(260)]
ev=[[ (v[i]*v[j])%P for (i,j) in mons] for v in samp]
r2=rank_mod(ev)
print("h0(O_X(2)) from evaluation =",r2," quadrics in ideal:",231-r2)
Q=nullspace_mod(ev,231)  # coefficient vectors of quadrics
def Fval(q,v): return sum(c*v[i]*v[j] for c,(i,j) in zip(q,mons))%P
def Bval(q,u,v): # polarization: F(u+v)-F(u)-F(v) = 2B
    return sum(c*(u[i]*v[j]+u[j]*v[i]) for c,(i,j) in zip(q,mons))%P
def grad(q,v):
    g=[0]*21
    for c,(i,j) in zip(q,mons):
        if c:
            g[i]=(g[i]+c*v[j])%P; g[j]=(g[j]+c*v[i])%P
    return g
pP=vecW(*pts[0]); pQ=vecW(*pts[1])
print("Jacobian rank of quadrics at P (codim 13 expected):",rank_mod([grad(q,pP) for q in Q]))
# conic test: m in affine T_P cap T_Q
# intersection of spans: solve a*TP = b*TQ
Mx=[[TP[r][c] for r in range(len(TP))]+[(-TQ[r][c])%P for r in range(len(TQ))] for c in range(21)]
kern=nullspace_mod(Mx,len(TP)+len(TQ))
inter=[]
for k in kern:
    m=[sum(k[r]*TP[r][c] for r in range(len(TP)))%P for c in range(21)]
    if any(m): inter.append(m)
print("dim affine T_P cap T_Q =",rank_mod(inter) if inter else 0)
m0=inter[0]
Fm=[Fval(q,m0) for q in Q]; Bpq=[Bval(q,pP,pQ) for q in Q]
# need lam^2*F(m0) + 2*B(p,q)... with param s^2 p + s t lam m0 + t^2 q: coefficient s^2t^2: lam^2 F(m0) + Bval(p,q) (Bval = F(p+q)-F(p)-F(q))
print("rank of [F(m0); Bpq] (1 => conic exists):",rank_mod([Fm,Bpq]))
print("B(P,m0) all zero:",all(Bval(q,pP,m0)==0 for q in Q)," B(Q,m0) all zero:",all(Bval(q,pQ,m0)==0 for q in Q))
print("F(m0) nonzero:",any(Fm)," B(P,Q) nonzero:",any(Bpq))
