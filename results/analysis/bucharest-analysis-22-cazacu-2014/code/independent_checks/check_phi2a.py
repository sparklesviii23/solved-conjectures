import sympy as sp, random
random.seed(1)
for N in (3,4,5):
  for n in (3,4,5):
    X=sp.symbols('x0:%d'%N)
    A=[[sp.Rational(random.randint(-9,9),4) for _ in range(N)] for _ in range(n)]
    rho2=[sum((X[k]-a[k])**2 for k in range(N)) for a in A]
    phi=sp.Mul(*[r**sp.Rational(-(N-2),2*n) for r in rho2])
    V=sum(sum((A[i][k]-A[j][k])**2 for k in range(N))/(rho2[i]*rho2[j]) for i in range(n) for j in range(i+1,n))
    mu0=sp.Rational((N-2)**2,n**2)
    lap=sum(sp.diff(phi,x,2) for x in X)
    rel=0
    for _ in range(5):
      pt={x:sp.Rational(random.randint(-30,30),7) for x in X}
      a=sp.N(lap.subs(pt),50); b=sp.N((mu0*V*phi).subs(pt),50)
      rel=max(rel,abs((a+b)/b))
    print(f"N={N} n={n}: max |Δφ+µ0Vφ|/|µ0Vφ| over 5 exact rational pts = {sp.N(rel,5)}")
