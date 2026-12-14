"""Replay for the one-colour invertible mixed-chart classification of Iantovics-Nichita (2021) Eqs. (5)-(9).

Source: L. B. Iantovics, F. F. Nichita, Axioms 10(3) (2021) 146, Section 2, doi:10.3390/axioms10030146.
Part 1: exhaustive enumeration over finite cyclic groups Z/n and fields GF(p), compared with the
classification theorem. Part 2: windows of Z and Z^2 for the infinite-order (total preorder) branches.
Pure Python 3. Run:  python replay.py
"""
import itertools, sys
def run(n, p):
    # projective points (d,e,k) over GF(p), normalized
    pts=set()
    for v in itertools.product(range(p),repeat=3):
        if v==(0,0,0): continue
        i=next(j for j in range(3) if v[j]); inv=pow(v[i],p-2,p)
        pts.add(tuple(x*inv%p for x in v))
    allowed=[u for u in pts if ((u[2]-u[0])*(u[2]+u[1]))%p]
    def ok(U1,U2,U3):
        d1,e1,k1=U1; d2,e2,k2=U2; d3,e3,k3=U3
        Pd,Pe,Pk=d2*d1,e2*e1,d1*k2+e2*k1
        F=Pd*k3-Pk*d3; G=Pd*e3-Pe*d3; H=Pk*e3-Pe*k3
        L=d2*(k1*e3-e1*k3)+d3*e1*k2
        return all(t%p==0 for t in (F,G,H,L))
    sols=[]
    for m in itertools.product(allowed,repeat=n):
        if all(ok(m[x],m[y],m[(x+y)%n]) for x in range(n) for y in range(n)): sols.append(m)
    return allowed, sols
def typ(u,p):
    d,e,k=u
    if d and e: return 'A'
    if d: return 'Bd'
    if e: return 'Be'
    return 'N'
def predicted(n,p,allowed):
    subgroups=[ [x for x in range(n) if x%(n//g)==0] for g in range(1,n+1) if n%g==0]
    N=(0,0,1)
    out=set()
    out.add(tuple([N]*n))
    A=[u for u in allowed if typ(u,p)=='A']
    def mul(M2,M1):  # lower-triangular product in (d,e,k) coordinates
        d1,e1,k1=M1; d2,e2,k2=M2
        return (d2*d1%p, e2*e1%p, (d1*k2+e2*k1)%p)
    def norm(v):
        i=next(j for j in range(3) if v[j]); inv=pow(v[i],p-2,p); return tuple(x*inv%p for x in v)
    for S in subgroups:
        g=len(S); gen=n//g  # S = <gen>
        # case I: homomorphisms Z/g -> PAff: choose image of gen with order dividing g (projectively)
        for a in A:
            cur=(1,1,0); okk=True; vals={}
            for t in range(g):
                vals[(t*gen)%n]=cur; cur=norm(mul(a,cur))
            if cur!=(1,1,0): continue
            out.add(tuple(vals.get(x,N) for x in range(n)))
        for u in allowed:
            if typ(u,p) in ('Bd','Be'):
                out.add(tuple(u if x in S else N for x in range(n)))
    return out
CASES = [(1,3),(2,3),(3,3),(4,3),(2,5),(3,5),(5,2),(6,2),(4,2),(3,2),(5,3),(2,7),(3,7)]
ALLOK = True
for (n,p) in CASES:
    allowed,sols=run(n,p)
    pred=predicted(n,p,allowed)
    print(('PASS' if set(sols)==pred else 'FAIL'), f'Z/{n}, GF({p}): {len(sols)} solutions by exhaustive search = {len(pred)} predicted'); ALLOK &= set(sols)==pred
    if set(sols)!=pred:
        ex=list(set(sols)-pred)[:3]; print(' extra',ex, [[typ(u,p) for u in m] for m in ex]); print(' missing',list(pred-set(sols))[:3])
p=7
def ok(U1,U2,U3):
    d1,e1,k1=U1; d2,e2,k2=U2; d3,e3,k3=U3
    Pd,Pe,Pk=d2*d1,e2*e1,d1*k2+e2*k1
    F=Pd*k3-Pk*d3; G=Pd*e3-Pe*d3; H=Pk*e3-Pe*k3; L=d2*(k1*e3-e1*k3)+d3*e1*k2
    return all(t%p==0 for t in (F,G,H,L))
def norm(v):
    i=next(j for j in range(3) if v[j]%p); inv=pow(v[i]%p,p-2,p); return tuple(x*inv%p for x in v)
def mulm(M2,M1):
    d1,e1,k1=M1; d2,e2,k2=M2; return (d2*d1, e2*e1, d1*k2+e2*k1)
N=(0,0,1); W=12
def checkZ(m, dom):
    return all(ok(m(x),m(y),m(x+y)) for x in dom for y in dom if x+y in dom)
dom=range(-W,W+1)
kap=3
# Case I, S=Z, H={0}: phi trivial (identity), D=positives Bd(kap), E=negatives Be(-kap)
mI=lambda x: (1,1,0) if x==0 else ((1,0,kap) if x>0 else norm((0,1,-kap)))
# Case I, S=Z, H=2Z? not allowed (Z/2Z not torsion-free) -> expect failure
mbad=lambda x: (1,1,0) if x%2==0 else ((1,0,kap) if x>0 else norm((0,1,-kap)))
# Case I with S=2Z, H=4Z? no; S=2Z, H={0}, N on odds
mI2=lambda x: N if x%2 else ((1,1,0) if x==0 else ((1,0,kap) if x>0 else norm((0,1,-kap))))
# Case I with nontrivial phi on H: S=Z x? use G=Z, H={0} only. Test G=Z^2 below.
# Case II: D+ = Z>=0 Bd(kap), negatives Be(-kap)
mII=lambda x: (1,0,kap) if x>=0 else norm((0,1,-kap))
mIII=lambda x: norm((0,1,kap)) if x>=0 else (1,0,(-kap)%p)
# wrong kappa pairing should fail
mIIbad=lambda x: (1,0,kap) if x>=0 else norm((0,1,kap))
# non-cone D should fail
mnoncone=lambda x: (1,1,0) if x==0 else ((1,0,kap) if (x>0 and x!=5) or x==-5 else norm((0,1,-kap)))
EXPECT = {'I S=Z H=0':True,'I bad H=2Z':False,'I S=2Z':True,'II':True,'III':True,'II wrong kappa':False,'non-cone':False}
for name,m in [('I S=Z H=0',mI),('I bad H=2Z',mbad),('I S=2Z',mI2),('II',mII),('III',mIII),('II wrong kappa',mIIbad),('non-cone',mnoncone)]:
    r = checkZ(m,dom); print(('PASS' if r==EXPECT[name] else 'FAIL'), f'Z window [-12,12], {name}: equations hold = {r} (expected {EXPECT[name]})'); ALLOK &= r==EXPECT[name]
# Z^2, lexicographic preorder with H = {0} x Z carrying phi(h)= A^h, A in Stab_kappa: b = kap(a-c)
def powA(A,h):
    r=(1,1,0)
    B=A if h>=0 else None
    if h<0:
        # inverse of lower triangular [[a,0],[b,c]] up to scalar: [[c,0],[-b,a]]
        a_,c_,b_=A[0],A[1],A[2]; B=(c_, a_, (-b_)%p)
    for _ in range(abs(h)): r=norm(mulm(B,r))
    return r
a,c=2,3; b=(kap*(a-c))%p; A=norm((a,c,b))
def m2(v):
    x,y=v
    if x==0: return powA(A,y)
    return (1,0,kap) if x>0 else norm((0,1,-kap))
dom2=[(x,y) for x in range(-3,4) for y in range(-3,4)]
S2=set(dom2)
good=all(ok(m2(u),m2(w),m2((u[0]+w[0],u[1]+w[1]))) for u in dom2 for w in dom2 if (u[0]+w[0],u[1]+w[1]) in S2)
print('Z^2 lex, H=0xZ, phi(h)=A^h in Stab_kappa:', good)
A2=norm((2,3,1))
def m3(v):
    x,y=v
    if x==0: return powA(A2,y)
    return (1,0,kap) if x>0 else norm((0,1,-kap))
print('Z^2 lex, phi outside Stab_kappa (should fail):', all(ok(m3(u),m3(w),m3((u[0]+w[0],u[1]+w[1]))) for u in dom2 for w in dom2 if (u[0]+w[0],u[1]+w[1]) in S2))
ALLOK &= good and not all(ok(m3(u),m3(w),m3((u[0]+w[0],u[1]+w[1]))) for u in dom2 for w in dom2 if (u[0]+w[0],u[1]+w[1]) in S2)
print("ALL CHECKS PASSED" if ALLOK else "SOME CHECKS FAILED")
