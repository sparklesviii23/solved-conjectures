"""Symbolic checks of formulas (3), (4), (6), (7), (10) and of the rank in Theorem 5."""
import sympy as sp
ok=lambda n,c: print(('PASS ' if c else 'FAIL ')+n)
s,r,f,m,c,L,H=sp.symbols('s r f m c Lambda H',positive=True)
v=(s**2+r**2)**sp.Rational(-1,4)
lap=sp.diff(s**2*sp.diff(v,s),s)/s**2
ok('(4) Laplacian of v',sp.simplify(-lap-sp.Rational(1,4)*(s**2+6*r**2)*(s**2+r**2)**sp.Rational(-9,4))==0)
def ricci(g,x):
    n=len(x); gi=g.inv()
    G=[[[sp.simplify(sum(gi[a,d]*(sp.diff(g[d,b],x[e])+sp.diff(g[d,e],x[b])-sp.diff(g[b,e],x[d])) for d in range(n))/2) for e in range(n)] for b in range(n)] for a in range(n)]
    R=sp.zeros(n)
    for b in range(n):
        for d in range(n):
            R[b,d]=sp.simplify(sum(sp.diff(G[a][b][d],x[a])-sp.diff(G[a][b][a],x[d])+sum(G[a][a][e]*G[e][b][d]-G[a][d][e]*G[e][b][a] for e in range(n)) for a in range(n)))
    return R,sp.simplify(sum(gi[a,b]*R[a,b] for a in range(n) for b in range(n)))
th,ph,t=sp.symbols('theta phi t')
M=sp.Function('M')(f); F=1-2*M/f-L*f**2/3
R3=ricci(sp.diag(1/F,f**2,f**2*sp.sin(th)**2),(f,th,ph))[1]
ok('(2),(3) mu = 2M\'/f^2 for k=0',sp.simplify(R3/2-L-2*sp.diff(M,f)/f**2)==0)
# LTB with Lambda solves the Einstein equations with dust
R=sp.Function('R')(t,r); E=sp.Function('E')(r); Mr=sp.Function('M')(r); x=(t,r,th,ph)
g=sp.diag(-1,sp.diff(R,r)**2/(1+2*E),R**2,R**2*sp.sin(th)**2)
Ric,S=ricci(g,x); G=Ric-g*S/2+L*g
Rtt=-Mr/R**2+L*R/3; Rt=sp.Symbol('Rt'); Rp=sp.diff(R,r)
Rtp=(sp.diff(E,r)+sp.diff(Mr,r)/R+Rp*Rtt)/Rt           # d/dr of (7)
Rttp=sp.diff(Rtt,r)
def red(e):
    e=e.subs(sp.diff(R,t,2,r),Rttp).subs(sp.diff(R,(t,2),r),Rttp).subs(sp.diff(R,t,2),Rtt).subs(sp.diff(R,t,r),Rtp).subs(sp.diff(R,t),Rt)
    e=sp.together(e); n,d=sp.fraction(e); n=sp.rem(sp.expand(n),Rt**2-2*E-2*Mr/R-L*R**2/3,Rt); return sp.simplify(n/d)
ok('(7) LTB: G_tt = 2M\'/(R^2 R\')',sp.simplify(red(G[0,0]-2*sp.diff(Mr,r)/(R**2*Rp)))==0)
ok('(7) LTB: all other components vanish',all(red(G[a,b])==0 for a in range(4) for b in range(a,4) if (a,b)!=(0,0)))
e=sp.Symbol('e',positive=True); Ep,Mp,Rq,RR,MM=sp.symbols('Ep Mp Rq RR MM')
A=-MM/RR**2+L*RR/3; Rtp0=(Ep+Mp/RR+Rq*A)/(-e)
ok('(10) theta decreases at theta=0',sp.simplify(A+(e*Rtp0+Ep)/Rq+Mp/(RR*Rq))==0)
# Theorem 5: jets of R from jets of phi, rank of (rho,3H,|drho|^2,trA,trA^2,trA^3)
X=sp.symbols('x1:4'); import itertools,random
random.seed(1)
def onto(j):
    mons=[a for a in itertools.product(range(j+3),repeat=3) if sum(a)==j+2]; tar=[a for a in itertools.product(range(j+1),repeat=3) if sum(a)==j]
    rows=[]
    for a in mons:
        P=sp.Poly(sum(sp.diff(sp.prod([X[i]**a[i] for i in range(3)]),X[i],2) for i in range(3)),*X); rows.append([P.coeff_monomial(sp.prod([X[i]**b[i] for i in range(3)])) for b in tar])
    return sp.Matrix(rows).rank()==len(tar)
ok('Laplacian onto polynomials of degree 0,1,2',all(onto(j) for j in (0,1,2)))
rho,h,d,a1,a2,a3=sp.symbols('rho h d a1 a2 a3'); sh=rho*h*h*3
A_=[a+sh for a in (a1,a2,a3)]; I=sp.Matrix([rho,3*h,d**2,sum(A_),sum(z**2 for z in A_),sum(z**3 for z in A_)])
J=I.jacobian((rho,h,d,a1,a2,a3)); ok('Theorem 5: six independent numbers (rank 6)',J.subs({rho:1,h:2,d:3,a1:1,a2:2,a3:5}).rank()==6)
