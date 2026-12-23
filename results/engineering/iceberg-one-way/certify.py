"""Exact check (integers and fractions only, no floating point) of Lemma 4 and Lemma 5 in PROOF.md.

A. For 2<=n<=17 the polynomials P_n''(z), divided by z when n is odd, are pairwise coprime, and P_2'', P_3''/z have no zero.
B. Each function v in coefs.json has no critical point on the sphere other than the two poles, and both poles are nondegenerate.
   |grad v|^2 = s^2 (A^2 + (1-c^2) B^2),  c=cos(2 phi),  A,B polynomials in (z,c).  (PROOF.md: v is f, B is D.)
   The box 0<=z<=1, -1<=c<=1 is split until on each piece the Bernstein coefficients of A have one strict sign,
   or those of B have one strict sign and the piece does not touch c=+-1.  The other half follows from v(-z,-c)=-v(z,c).
"""
import json,sys
from fractions import Fraction as Q
from math import comb
def padd(a,b): n=max(len(a),len(b)); return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(n)]
def pmul(a,b):
    r=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return r
def psc(a,k): return [k*x for x in a]
def pdiff(a,m=1):
    for _ in range(m): a=[i*a[i] for i in range(1,len(a))] or [Q(0)]
    return a
def leg(N):
    P=[[Q(1)],[Q(0),Q(1)]]
    for n in range(1,N): P.append(padd(psc([Q(0)]+P[n],Q(2*n+1,n+1)),psc(P[n-1],Q(-n,n+1))))
    return P
def trim(a):
    a=list(a)
    while a and a[-1]==0: a.pop()
    return a
def pgcd(a,b):
    a,b=trim(a),trim(b)
    while b:
        while len(a)>=len(b):
            k=a[-1]/b[-1]; d=len(a)-len(b)
            a=trim([x-(k*b[i-d] if i>=d else 0) for i,x in enumerate(a)][:-1])
            if not a: break
        a,b=b,a
    return a
P=leg(18)
def cheb(k):
    T=[[Q(1)],[Q(0),Q(1)]]; U=[[Q(1)],[Q(0),Q(2)]]
    for _ in range(k):
        T.append(padd(psc([Q(0)]+T[-1],Q(2)),psc(T[-2],Q(-1)))); U.append(padd(psc([Q(0)]+U[-1],Q(2)),psc(U[-2],Q(-1))))
    return T,U
T,U=cheb(10); S2=[Q(1),Q(0),Q(-1)]      # s^2=1-z^2
def spow(k): r=[Q(1)]; [r:=pmul(r,S2) for _ in range(k)]; return r
def AB(coef):
    """matrices A[i][j], B[i][j] of z^i c^j"""
    A={};B={}
    def add(M,pz,pc):
        for i,x in enumerate(pz):
            for j,y in enumerate(pc):
                if x*y: M[i,j]=M.get((i,j),Q(0))+x*y
    for n,m,c in coef:
        c=Q(c)
        if not (m%2==0 and (n+m//2)%2==1 and 2<=n<=17 and 0<=m<=n): raise SystemExit('FAIL: term outside the class (13)')
        q=psc(pdiff(P[n],m),c); dq=pdiff(q)
        if m==0: add(A,psc(dq,Q(-1)),[Q(1)]); continue
        k=m//2; add(A,padd(psc(pmul(spow(k-1),[Q(0)]+q),Q(m)),psc(pmul(spow(k),dq),Q(-1))),T[k]); add(B,psc(pmul(spow(k-1),q),Q(-m)),U[k-1])
    def mat(M): I=max(i for i,_ in M); J=max(j for _,j in M); return [[M.get((i,j),Q(0)) for j in range(J+1)] for i in range(I+1)]
    return mat(A),mat(B)
def tobern(M):
    """Bernstein coefficients on z in [0,1], c in [-1,1], scaled to integers"""
    I=len(M)-1; J=len(M[0])-1
    # c=2w-1
    N=[[Q(0)]*(J+1) for _ in M]
    for i in range(I+1):
        r=[Q(0)]
        for j in range(J,-1,-1): r=padd(pmul(r,[Q(-1),Q(2)]),[M[i][j]])
        for j,x in enumerate(r[:J+1]): N[i][j]=x
    f=lambda a:[sum(Q(comb(k,i),comb(len(a)-1,i))*a[i] for i in range(k+1)) for k in range(len(a))]
    N=[f(r) for r in N]; N=[list(r) for r in zip(*[f(list(c)) for c in zip(*N)])]
    from math import lcm
    L=1
    for r in N:
        for x in r: L=lcm(L,x.denominator)
    return [[int(x*L) for x in r] for r in N]
def split_rows(M):
    """halve in the first variable; both halves are multiplied by 2^deg to stay integer"""
    n=len(M)-1; W=[list(r) for r in M]; L=[None]*(n+1); R=[None]*(n+1); L[0]=[x<<n for x in W[0]]; R[n]=[x<<n for x in W[n]]
    for k in range(1,n+1):
        W=[[a+b for a,b in zip(W[i],W[i+1])] for i in range(len(W)-1)]; L[k]=[x<<(n-k) for x in W[0]]; R[n-k]=[x<<(n-k) for x in W[-1]]
    return L,R
tr=lambda M:[list(r) for r in zip(*M)]
def sign(M):
    lo=min(map(min,M)); hi=max(map(max,M)); return 1 if lo>0 else -1 if hi<0 else 0
def certify(coef,maxdepth=40):
    A,B=map(tobern,AB(coef)); st=[(A,B,0,0,Q(0),Q(1),Q(-1),Q(1))]; n=0; dm=0
    while st:
        A,B,dz,dc,z0,z1,c0,c1=st.pop(); n+=1; dm=max(dm,dz+dc)
        if sign(A) or (c0>-1 and c1<1 and sign(B)): continue
        if dz+dc>=maxdepth: return False,n,(float(z0),float(z1),float(c0),float(c1))
        if dz<=dc:
            (a,b),(d,e)=split_rows(A),split_rows(B); h=(z0+z1)/2; st+=[(a,d,dz+1,dc,z0,h,c0,c1),(b,e,dz+1,dc,h,z1,c0,c1)]
        else:
            (a,b),(d,e)=split_rows(tr(A)),split_rows(tr(B)); h=(c0+c1)/2; st+=[(tr(a),tr(d),dz,dc+1,z0,z1,c0,h),(tr(b),tr(e),dz,dc+1,z0,z1,h,c1)]
    return True,n,dm
def partA():
    R={}
    for n in range(2,18):
        q=pdiff(P[n],2); R[n]=q[1:] if n%2 else q
        if (q[0]==0)!=(n%2==1): raise SystemExit('FAIL: parity')
    ok=len(trim(R[2]))==1 and len(trim(R[3]))==1; k=0
    for n in R:
        for m in R:
            if n<m: k+=1; ok&=len(pgcd(R[n],R[m]))==1
    return ok,k
if __name__=='__main__':
    bad=0
    def rep(ok,t):
        global bad; bad+=not ok; print('PASS' if ok else 'FAIL',t,flush=True)
    C=json.load(open(sys.path[0]+'/coefs.json')); names=sys.argv[1:] or ['A']+list(C)
    rep(set(C)=={'general','no4','no5','no6','no7'},'coefs.json has the five functions of Lemma 5')
    for nm in names:
        if nm=='A': ok,k=partA(); rep(ok,f'A: P_n\'\'(z) (divided by z for odd n), 2<=n<=17: {k} pairs, all coprime; n=2,3 constant'); continue
        ex={'general':[], 'no4':[4],'no5':[5],'no6':[6],'no7':[7]}[nm]; deg=sorted({n for n,_,_ in C[nm]}); rep(not set(ex)&set(deg) and min(deg)>=2,f'B: {nm}: degrees used {deg}')
        ok,n,i=certify(C[nm]); rep(ok,f'B: {nm}: only the two poles are critical, both nondegenerate ({n} boxes, info {i})')
    rep('general' not in names or max(n for n,_,_ in C['general'])<=7,'the general function uses degrees <=7 only')
    print('certify:',('ALL PASS' if not bad else f'{bad} FAIL')); sys.exit(bad>0)
