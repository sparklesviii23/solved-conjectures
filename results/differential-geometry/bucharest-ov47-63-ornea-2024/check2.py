# Replay: python3 -I check2.py
# Symbolic checks for proof.md (OV Question 47.63), sympy only.
#  C1  Ric(omega) = Ric(omega~) + (n/2) d^c theta for omega = dd^c phi/phi (n=2, generic phi).
#  C2  Hopf weights: K = L^a with a = -n/(2p) for phi=|z|^{2p}; Jordan block A: a = log(det A)/log(chi)*(-1) < 0.
#  C3  Inoue S^0 (Tricerri) and S^+ (metric i dw^dwb/y^2 + i eta^etab): LCK with theta = dy/y; a = 1/2 and a = 1.
#  C4  Tot°(K_X): weight of the tautological volume form gives a = -1/2; Tot°(K_X^{-1}) gives a = +1/2.
#  C5  Vaisman criterion on Hopf: for phi_eps = |z|^2 + eps Re z1^2 the rotation field IV is not a homothety of phi_eps.
import sympy as sp
z1,z2=sp.symbols('z1 z2'); w1,w2=sp.symbols('w1 w2')   # w = conj(z), treated as independent
def ddbar(F,Z=(z1,z2),W=(w1,w2)): return sp.Matrix(2,2,lambda j,k: sp.diff(F,Z[j],W[k]))
ok=True
# C1: coefficients of sqrt(-1) dz_j ^ dzbar_k ; dd^c = 2 sqrt(-1) d dbar
phi=sp.Function('phi')(z1,z2,w1,w2)
g=2*ddbar(phi)/phi; gt=2*ddbar(phi)
Ric=-ddbar(sp.log(g.det())); Rict=-ddbar(sp.log(gt.det())); dctheta=2*ddbar(sp.log(phi))
r=sp.simplify(Ric-Rict-(sp.Rational(2,2))*dctheta)
print('C1 Ric - Ric~ - (n/2)d^c theta =',r.applyfunc(sp.simplify)==sp.zeros(2,2)); ok&= r.applyfunc(sp.simplify)==sp.zeros(2,2)
# C2
p,lam=sp.symbols('p lam',positive=True); n=2
chi=lam**(2*p); detA=lam**n            # A = lam*Id: Omega~ -> lam^n Omega~ ; gamma^*Omega~ = chi^(-a) Omega~
a=sp.solve(sp.Eq(chi**(-sp.Symbol('a')),detA),sp.Symbol('a'))[0]
print('C2 diagonal Hopf a =',sp.simplify(a),' (p=1:',sp.simplify(a.subs(p,1)),')'); ok&= sp.simplify(a.subs(p,1)+1)==0
c=sp.Rational(1,3); l=sp.Rational(1,2)   # Jordan block, eigenvalue 1/2, any chi=c in (0,1)
aJ=-sp.log(l**2)/sp.log(c); print('C2 Jordan block (lam=1/2, chi=1/3) a =',sp.nsimplify(aJ),float(aJ)); ok&= float(aJ)<0
# C3 Inoue: real-coordinate exterior algebra
x,y,u,v=sp.symbols('x y u v',real=True); X=[x,y,u,v]; I=sp.I
def wedge(A,B):
    R={}
    for ka,va in A.items():
        for kb,vb in B.items():
            if set(ka)&set(kb): continue
            idx=list(ka+kb); s=1
            for i in range(len(idx)):
                for j in range(len(idx)-1-i):
                    if idx[j]>idx[j+1]: idx[j],idx[j+1]=idx[j+1],idx[j]; s=-s
            R[tuple(idx)]=R.get(tuple(idx),0)+s*va*vb
    return {k:sp.simplify(e) for k,e in R.items() if sp.simplify(e)!=0}
def add(A,B,c=1):
    R=dict(A)
    for k,e in B.items(): R[k]=R.get(k,0)+c*e
    return {k:sp.simplify(e) for k,e in R.items() if sp.simplify(e)!=0}
def d(A):
    R={}
    for k,e in A.items():
        for i in range(4):
            if i not in k and sp.diff(e,X[i])!=0: R=add(R,wedge({(i,):sp.diff(e,X[i])},{k:1}))
    return R
def one(*cs): return {(i,):sp.sympify(ci) for i,ci in enumerate(cs) if ci!=0}
cj=lambda A:{k:sp.conjugate(e) for k,e in A.items()}
dw=one(1,I,0,0); dz=one(0,0,1,I); th=one(0,1/y,0,0)
om0=add(wedge({():I/y**2},wedge(dw,cj(dw))),wedge({():I*y},wedge(dz,cj(dz))))   # Tricerri S^0
eta=add(dz,one(-v/y,-I*v/y,0,0))
omp=add(wedge({():I/y**2},wedge(dw,cj(dw))),wedge({():I},wedge(eta,cj(eta))))   # S^+
for name,om in [('S0',om0),('S+',omp)]:
    res=add(d(om),wedge(th,om),-1)==({})
    print('C3',name,'d omega = (dy/y)^omega :',res); ok&=res
al=sp.symbols('alpha',positive=True)
# S^0: g0:(z,w)->(beta z, alpha w), |beta|^2 alpha=1; omega~=omega/y scales by alpha^-1 ; |g0^*Omega~| = alpha|beta| = alpha^(1/2)
a0=sp.solve(sp.Eq((1/al)**(-sp.Symbol('a')),sp.sqrt(al)),sp.Symbol('a')); print('C3 S0 a =',a0); ok&= a0==[sp.Rational(1,2)]
ap=sp.solve(sp.Eq((1/al)**(-sp.Symbol('a')),al),sp.Symbol('a')); print('C3 S+ a =',ap); ok&= ap==[1]
# C4: v -> lam v on Tot°(N); phi=|v|^2 -> lam^2 phi ; tautological form Omega~ = t^k dt^dx ; k=0 for N=K_X, k=-2 for N=K_X^{-1}
for k,name in [(0,'K_X'),(-2,'K_X^-1')]:
    ak=sp.solve(sp.Eq((lam**2)**(-sp.Symbol('a')),lam**(k+1)),sp.Symbol('a')); print('C4 N =',name,' a =',ak)
    ok&= ak==[sp.Rational(-1,2) if k==0 else sp.Rational(1,2)]
# C5: phi_eps(e^{is} z) / phi_eps(z) not constant in z
eps,s=sp.symbols('eps s',real=True)
pe=lambda Z1,Z2: Z1*sp.conjugate(Z1)+Z2*sp.conjugate(Z2)+eps*sp.re(Z1**2)
ratio1=sp.simplify(pe(sp.exp(I*s)*1,0)/pe(1,0)); ratio2=sp.simplify(pe(0,sp.exp(I*s))/pe(0,1))
print('C5 ratio at (1,0):',ratio1,'  at (0,1):',ratio2); ok&= sp.simplify(ratio1-ratio2)!=0
print('ALL PASS' if ok else 'FAIL')
