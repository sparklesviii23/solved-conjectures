# Replay: python3 -I dela.py p e
# Nonzero Delannoy residues mod p^e in [0,p^r)^2.  Generating function 1/Q, Q=1-X-Y-XY.
# States P/Q^{p^{e-1}}; transition (i,j): P -> Lambda_{i,j}(P * Q^{p^e-p^{e-1}}),
# valid because Q^{p^e} = Q(X^p,Y^p)^{p^{e-1}} mod p^e.  Entry D(m,n) mod p^e = P(0,0) after
# reading the base-p digit pairs of (m,n), least significant first.
# Certificate: Moore-minimise the automaton for the output [P(0,0) != 0], then check that the
# count sequence a_r satisfies (x-c)^e x^{r0} exactly on S consecutive indices (S = #min states).
import sys
from fractions import Fraction
p,e=int(sys.argv[1]),int(sys.argv[2]); R=p**e; d=p**(e-1)
def mul(A,B):
    n1,m1=len(A),len(A[0]); n2,m2=len(B),len(B[0])
    C=[[0]*(m1+m2-1) for _ in range(n1+n2-1)]
    for i in range(n1):
        for j in range(m1):
            a=A[i][j]
            if a:
                for k in range(n2):
                    Ck=C[i+k]; Bk=B[k]
                    for l in range(m2):
                        if Bk[l]: Ck[j+l]=(Ck[j+l]+a*Bk[l])%R
    return C
Q=[[1,R-1],[R-1,R-1]]
def power(A,k):
    out=[[1]]
    for _ in range(k): out=mul(out,A)
    return out
Mult=power(Q,R-d)
init=power(Q,d-1)
def norm(P):
    D=d+1
    return tuple(tuple((P[i][j] if i<len(P) and j<len(P[0]) else 0) for j in range(D)) for i in range(D))
def lams(P):
    F=mul([list(r) for r in P],Mult)
    nF,mF=len(F),len(F[0])
    for a in range(nF):
        for b in range(mF):
            if F[a][b] and (a//p>d or b//p>d): raise Exception('degree overflow')
    out=[]
    for i in range(p):
        for j in range(p):
            out.append(norm([[F[p*a+i][p*b+j] if p*a+i<nF and p*b+j<mF else 0 for b in range(d+1)] for a in range(d+1)]))
    return out
s0=norm(init); idx={s0:0}; states=[s0]; trans=[]
k=0
while k<len(states):
    row=[]
    for t in lams(states[k]):
            if t not in idx: idx[t]=len(states); states.append(t)
            row.append(idx[t])
    trans.append(row); k+=1
S0=len(states)
out=[1 if s[0][0]%R else 0 for s in states]
# Moore minimisation
cls=out[:]
while True:
    sig={}; new=[]
    for s in range(S0):
        key=(cls[s],tuple(cls[t] for t in trans[s]))
        if key not in sig: sig[key]=len(sig)
        new.append(sig[key])
    if len(set(new))==len(set(cls)): cls=new; break
    cls=new
S=len(set(cls))
# count vector over minimal classes
mt={}
for s in range(S0): mt[cls[s]]=[cls[t] for t in trans[s]]
mo={cls[s]:out[s] for s in range(S0)}
c=sum(1 for a in range(p) for b in range(p) if mo[mt[cls[0]][a*p+b]]) # entries D(a,b), a,b<p nonzero mod p^e ... (mod p count computed separately below)
# mod p count c_p: number of D(a,b) (a,b<p) nonzero mod p
Dm=[[0]*p for _ in range(p)]
for a in range(p):
    for b in range(p):
        Dm[a][b]=1 if a==0 or b==0 else Dm[a-1][b]+Dm[a][b-1]+Dm[a-1][b-1]
cp=sum(1 for a in range(p) for b in range(p) if Dm[a][b]%p)
L=S+60+e
vec={cls[0]:1}; seq=[]
for r in range(L):
    seq.append(sum(v for s,v in vec.items() if mo[s]))
    nv={}
    for s,v in vec.items():
        for t in mt[s]: nv[t]=nv.get(t,0)+v
    vec=nv
# smallest r0 with (x-c)^e annihilating from r0 on, checked on S consecutive terms after r0
from math import comb
def ann(r): return sum(comb(e,k)*(-cp)**(e-k)*seq[r+k] for k in range(e+1))
r0=next(r for r in range(60) if all(ann(rr)==0 for rr in range(r,r+S)))
# fit polynomial: a_r = cp^r * poly(r) for r>=r0; get poly by Lagrange on r0..r0+e-1
pts=[(r,Fraction(seq[r],cp**r)) for r in range(r0,r0+e)]
def interp(x):
    tot=Fraction(0)
    for i,(xi,yi) in enumerate(pts):
        t=yi
        for j,(xj,_) in enumerate(pts):
            if j!=i: t*=Fraction(x-xj,xi-xj)
        tot+=t
    return tot
# coefficients via solving Vandermonde
import itertools
n=e; M=[[Fraction(r)**k for k in range(n)]+[y] for r,y in pts]
for col in range(n):
    piv=next(i for i in range(col,n) if M[i][col]!=0); M[col],M[piv]=M[piv],M[col]
    M[col]=[x/M[col][col] for x in M[col]]
    for i in range(n):
        if i!=col: M[i]=[a-M[i][col]*b for a,b in zip(M[i],M[col])]
coef=[M[k][n] for k in range(n)]
ok=all(Fraction(seq[r],cp**r)==sum(coef[k]*r**k for k in range(n)) for r in range(r0,L))
print(f'p={p} e={e} reachable={S0} minimal={S} c_p={cp} r0={r0} poly(r) coeffs (deg asc)={[str(x) for x in coef]} leading_nonzero={coef[-1]!=0} check_ok={ok}')
print('a_r for r<8:',seq[:8])
