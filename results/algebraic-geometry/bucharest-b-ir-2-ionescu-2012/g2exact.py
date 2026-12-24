# Exact (rational) certificate for the G2 horospherical 7-fold X = closure G2.[v1+v2] in P(V7+V14).
# Run: python3 -I g2exact.py
# Prints: dim X, a Terracini lower bound for dim SX, the conic C0 through p0, the rank of the
# stabilizer orbit of a point y0 of C0 (=7 means conics from p0 sweep out a dense subset),
# and the index from the Weyl-dimension Hilbert function.
import itertools
from fractions import Fraction as Fr

W = [(1,0,0),(0,1,0),(0,0,1),(0,0,0),(-1,0,0),(0,-1,0),(0,0,-1)]
def wkey(w): return (w[0]-w[2], w[1]-w[2])
phi = {}
def addform(idx,c):
    for perm in itertools.permutations(range(3)):
        sgn=1
        for a in range(3):
            for b in range(a+1,3):
                if perm[a]>perm[b]: sgn=-sgn
        t=tuple(idx[perm[k]] for k in range(3))
        phi[t]=phi.get(t,0)+sgn*c
addform((0,1,2),1); addform((4,5,6),1)
for i in range(3): addform((3,i,4+i),1)
ph=lambda i,j,k: phi.get((i,j,k),0)

def rref_null(rows,n):
    M=[[Fr(x) for x in r] for r in rows]; piv=[]; r=0
    for c in range(n):
        pr=next((i for i in range(r,len(M)) if M[i][c]!=0),None)
        if pr is None: continue
        M[r],M[pr]=M[pr],M[r]; inv=1/M[r][c]; M[r]=[x*inv for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]!=0:
                f=M[i][c]; M[i]=[a-f*b for a,b in zip(M[i],M[r])]
        piv.append(c); r+=1
    free=[c for c in range(n) if c not in piv]
    out=[]
    for f in free:
        v=[Fr(0)]*n; v[f]=Fr(1)
        for i,c in enumerate(piv): v[c]=-M[i][f]
        out.append(v)
    return out, len(piv)
def rank(vecs):
    if not vecs: return 0
    return rref_null(vecs,len(vecs[0]))[1]

# g2 = stabilizer of phi, computed weight space by weight space
eqs=[]
for (i,j,k) in itertools.combinations(range(7),3):
    r=[0]*49
    for m in range(7):
        r[m*7+i]+=ph(m,j,k); r[m*7+j]+=ph(i,m,k); r[m*7+k]+=ph(i,j,m)
    eqs.append(r)
classes={}
for m in range(7):
    for i in range(7):
        classes.setdefault(wkey(tuple(W[m][a]-W[i][a] for a in range(3))),[]).append(m*7+i)
g2=[]
for key,cols in classes.items():
    sub=[[r[c] for c in cols] for r in eqs if any(r[c] for c in cols)]
    ns=rref_null(sub,len(cols))[0] if sub else [[Fr(int(a==b)) for a in range(len(cols))] for b in range(len(cols))]
    for v in ns:
        full=[Fr(0)]*49
        for t,c in enumerate(cols): full[c]=v[t]
        g2.append((key,[[full[m*7+i] for i in range(7)] for m in range(7)]))
assert len(g2)==14
ell=(3,1)
lv=lambda k:k[0]*ell[0]+k[1]*ell[1]
def mm(A,B): return [[sum(A[i][t]*B[t][j] for t in range(7)) for j in range(7)] for i in range(7)]
def br(A,B):
    X=mm(A,B); Y=mm(B,A); return [[X[i][j]-Y[i][j] for j in range(7)] for i in range(7)]
G=[M for _,M in g2]
# coordinates on g2: express matrix in basis G (solve once via pivot entries)
flat=[[M[a][b] for a in range(7) for b in range(7)] for M in G]
cols=[]
for c in range(49):
    if rank([[f[cc] for cc in cols+[c]] for f in flat])>len(cols): cols.append(c)
    if len(cols)==14: break
def vec(x,M): return list(x)+[M[c//7][c%7] for c in cols]
def act(A,x,M,c=0):
    return [sum(A[i][j]*x[j] for j in range(7))+c*x[i] for i in range(7)], br(A,M)
roots=[(k,M) for k,M in g2 if k!=(0,0)]
theta=max(roots,key=lambda t:lv(t[0])); mtheta=min(roots,key=lambda t:lv(t[0]))
hw=max(range(7),key=lambda i:lv(wkey(W[i])))
v1=[Fr(int(i==hw)) for i in range(7)]; v2=theta[1]; F=mtheta[1]
def expnil(N):
    I=[[Fr(int(i==j)) for j in range(7)] for i in range(7)]
    S=[r[:] for r in I]; T=[r[:] for r in I]; f=1
    for k in range(1,8):
        T=mm(T,N); f*=k
        S=[[S[i][j]+T[i][j]/f for j in range(7)] for i in range(7)]
    return S
def gact(E,Ei,x,M): return [sum(E[i][j]*x[j] for j in range(7)) for i in range(7)], mm(mm(E,M),Ei)
def tangent(x,M):
    out=[vec(x,M)]
    for A in G:
        ax,aM=act(A,x,M); out.append(vec(ax,aM))
    return out
p0=(v1,v2)
print("dim X =",rank(tangent(*p0))-1)
# conic C0 = closure of exp(tau F).p0 ; check it is a plane conic
def Fpow(k,x,M):
    for _ in range(k): x,M=act(F,x,M)
    return x,M
c1=vec(*act(F,*p0)); c2=vec(*Fpow(2,*p0)); c3=vec(*Fpow(3,*p0))
print("F^3 p0 = 0:",not any(c3)," span(p0,F p0,F^2 p0) rank:",rank([vec(*p0),c1,c2]))
E=expnil(F); Ei=expnil([[-a for a in r] for r in F])
y0=gact(E,Ei,*p0)
# stabilizer algebra of [p0] in g2 + C (C acting by scalars on V7): unknowns a_1..a_14, c, lam
P0=vec(*p0); V1=vec(v1,[[Fr(0)]*7 for _ in range(7)])
AP=[vec(*act(A,*p0)) for A in G]
rows=[[AP[b][t] for b in range(14)]+[V1[t],-P0[t]] for t in range(21)]
stab,_=rref_null(rows,16)
print("dim of stabilizer algebra of [p0] in g2+C (C = scalars on V7) =",len(stab))
orb=[vec(*y0)]
for s in stab:
    A=[[sum(s[b]*G[b][i][j] for b in range(14)) for j in range(7)] for i in range(7)]
    ax,aM=act(A,*y0,c=s[14]); orb.append(vec(ax,aM))
print("rank of stabilizer orbit of y0 (orbit dim) =",rank(orb)-1)
# Terracini lower bound at (p0,q) with q exact
N=[[sum(c*M[i][j] for c,(k,M) in zip([1,2,-1,3,1,-2],[r for r in roots if lv(r[0])<0])) for j in range(7)] for i in range(7)]
E2=expnil(N); E2i=expnil([[-a for a in r] for r in N])
q=gact(E2,E2i,[2*a for a in v1],v2)
print("Terracini rank <T_p0,T_q> (affine) =",rank(tangent(*p0)+tangent(*q)))
print("Terracini rank <T_p0,T_y0> (affine) =",rank(tangent(*p0)+tangent(*y0)))
# Hilbert function from Weyl dimensions, index
def dimV(a,b): return Fr((a+1)*(b+1)*(a+b+2)*(a+2*b+3)*(a+3*b+4)*(2*a+3*b+5),120)
h=[sum(dimV(a,t-a) for a in range(t+1)) for t in range(12)]
print("h0(O(t)), t=0..4:",[int(x) for x in h[:5]])
# Lagrange-interpolate degree-7 polynomial and test symmetry P(t) = -P(-i-t)
def interp(t):
    s=Fr(0)
    for a in range(8):
        term=h[a]
        for b in range(8):
            if b!=a: term*=Fr(t-b,a-b)
        s+=term
    return s
assert all(interp(t)==h[t] for t in range(8,12))
for i in range(1,9):
    if all(interp(t)==-interp(-i-t) for t in range(-12,12)): print("Serre symmetry => index i =",i)
print("Hilbert poly roots check: P(-1),P(-2),P(-3) =",interp(-1),interp(-2),interp(-3))
# union of conics h.C0 (h in Stab[p0]): differential of Stab x C0 -> X at (1,y0)
Fy0=vec(*act(F,*y0))
print("rank of Stab-orbit + tangent of C0 at y0 (8 => conics through p0 sweep a dense set):",rank(orb+[Fy0]))
# ---- exact general pair, quadric ideal I2, explicit conic ----
qv=vec(*q)
orbq=[qv]
for s in stab:
    A=[[sum(s[b]*G[b][i][j] for b in range(14)) for j in range(7)] for i in range(7)]
    ax,aM=act(A,*q,c=s[14]); orbq.append(vec(ax,aM))
print("dim of Stab[p0]-orbit of q (7 => (p0,q) lies in the open orbit of G2 x C* on X x X):",rank(orbq)-1)
# G2-module generated by p0^2 inside S^2 W ; quadrics vanishing on X = its annihilator
mons=[(i,j) for i in range(21) for j in range(i,21)]
midx={m:t for t,m in enumerate(mons)}
def sym(u,v):
    out=[Fr(0)]*231
    for i in range(21):
        if u[i]==0: continue
        for j in range(21):
            if v[j]==0: continue
            a,b=(i,j) if i<=j else (j,i)
            out[midx[(a,b)]]+=u[i]*v[j]
    return out
# express W-coordinates back to (x, M): M = sum of basis G with coefficients solving entry system
Ent=[[G[b][c//7][c%7] for b in range(14)] for c in cols]   # 14x14
def inv14(Mt):
    n=14; A=[r[:]+[Fr(int(i==j)) for j in range(n)] for i,r in enumerate(Mt)]
    for c in range(n):
        pr=next(i for i in range(c,n) if A[i][c]!=0); A[c],A[pr]=A[pr],A[c]
        iv=1/A[c][c]; A[c]=[x*iv for x in A[c]]
        for i in range(n):
            if i!=c and A[i][c]!=0:
                f=A[i][c]; A[i]=[a-f*b for a,b in zip(A[i],A[c])]
    return [r[n:] for r in A]
EntI=inv14(Ent)
def unvec(w):
    x=w[:7]; coef=[sum(EntI[b][k]*w[7+k] for k in range(14)) for b in range(14)]
    M=[[sum(coef[b]*G[b][i][j] for b in range(14)) for j in range(7)] for i in range(7)]
    return x,M
def actW(A,w,c=0): return vec(*act(A,*unvec(w),c=c))
def act_sym(A,f):  # derivation on S^2 W, f given as coefficient vector on monomials
    out=[Fr(0)]*231
    basisW=[[Fr(int(t==u)) for u in range(21)] for t in range(21)]
    AW=[actW(A,b) for b in basisW]
    for t,(i,j) in enumerate(mons):
        if f[t]==0: continue
        # e_i e_j -> (A e_i) e_j + e_i (A e_j)
        s1=sym(AW[i],basisW[j]); s2=sym(basisW[i],AW[j])
        for k in range(231): out[k]+=f[t]*(s1[k]+s2[k])
    return out
span=[sym(P0,P0)]
frontier=[span[0]]
while frontier:
    new=[]
    for f in frontier:
        for A in G:
            g=act_sym(A,f)
            if rank(span+[g])>len(span):
                span.append(g); new.append(g)
    frontier=new
print("dim G2-module generated by p0^2 in S^2W =",len(span))
# annihilator: quadric coefficient vectors c with sum c_m * span_m = 0 (pairing monomial basis with itself)
# convert symmetric-tensor coordinates to evaluation coordinates (monomial u_i u_j, i<j, has coefficient 2 in u(x)u)
evspan=[[x/(1 if mons[t][0]==mons[t][1] else 2) for t,x in enumerate(v)] for v in span]
I2,_=rref_null(evspan,231)
print("check: every quadric vanishes at q:",all(sum(cc*qv[i]*qv[j] for cc,(i,j) in zip(c,mons))==0 for c in I2))
print("number of independent quadrics vanishing on X =",len(I2))
def Fq(c,u): return sum(cc*u[i]*u[j] for cc,(i,j) in zip(c,mons))
def Bq(c,u,v): return sum(cc*(u[i]*v[j]+u[j]*v[i]) for cc,(i,j) in zip(c,mons))/2
def gradq(c,u):
    g=[Fr(0)]*21
    for cc,(i,j) in zip(c,mons):
        if cc: g[i]+=cc*u[j]; g[j]+=cc*u[i]
    return g
print("Jacobian rank of I2 at p0, at [v1], at [v2]:",rank([gradq(c,P0) for c in I2]),
      rank([gradq(c,V1) for c in I2]), rank([gradq(c,vec([Fr(0)]*7,v2)) for c in I2]))
# m0 = affine T_p0 cap T_q
TP=tangent(*p0); TQ=tangent(*q)
ker,_=rref_null([[TP[r][c] for r in range(len(TP))]+[-TQ[r][c] for r in range(len(TQ))] for c in range(21)],len(TP)+len(TQ))
inter=[[sum(k[r]*TP[r][c] for r in range(len(TP))) for c in range(21)] for k in ker]
inter=[v for v in inter if any(v)]
print("dim affine T_p0 cap T_q =",rank(inter))
m0=inter[0]
print("B(p0,m0)=0 and B(m0,q)=0 for all quadrics:",all(Bq(c,P0,m0)==0 and Bq(c,m0,qv)==0 for c in I2))
Fm=[Fq(c,m0) for c in I2]; Bpq=[Bq(c,P0,qv) for c in I2]
ratios=set(-2*b/f for f,b in zip(Fm,Bpq) if f!=0)
print("F(m0) zero exactly where B(p0,q) zero:",all((f==0)==(b==0) for f,b in zip(Fm,Bpq)))
print("lambda^2 = -2B(p0,q)/F(m0) is one constant:",ratios)
print("p0,m0,q independent:",rank([P0,m0,qv])==3)
